// ChatTPM — Cloudflare Worker (the real engine + "Connect with Atlassian" OAuth)
//
// One-time setup (yours — generates the only two things I can't make for you):
//   1) developer.atlassian.com -> create an OAuth 2.0 (3LO) app
//        Permissions: Jira API -> read:jira-work, offline_access
//        Callback URL:  https://<this-worker-url>/auth/callback
//   2) wrangler secret put ATL_CLIENT_ID
//      wrangler secret put ATL_CLIENT_SECRET
//      wrangler secret put ANTHROPIC_KEY
//      wrangler secret put APP_URL          # where index.html is hosted, e.g. https://chattpm.app
//
// Flow:  user clicks "Connect with Atlassian" -> /auth/login -> Atlassian consent ->
//        /auth/callback (stores tokens in httpOnly cookies) -> back to app ->
//        /api/read?board=KEY reads THEIR Jira with THEIR token and returns the watermelon read.

const MODEL = "claude-sonnet-4-6";
const SCOPES = "read:jira-work offline_access";

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const origin = env.APP_URL || "*";
    const cors = {
      "Access-Control-Allow-Origin": origin,
      "Access-Control-Allow-Credentials": "true",
      "Access-Control-Allow-Methods": "GET, OPTIONS",
      "Access-Control-Allow-Headers": "Content-Type",
    };
    if (request.method === "OPTIONS") return new Response(null, { headers: cors });

    const redirectUri = `${url.origin}/auth/callback`;

    try {
      if (url.pathname === "/auth/login") {
        const auth =
          "https://auth.atlassian.com/authorize?audience=api.atlassian.com" +
          `&client_id=${env.ATL_CLIENT_ID}` +
          `&scope=${encodeURIComponent(SCOPES)}` +
          `&redirect_uri=${encodeURIComponent(redirectUri)}` +
          `&state=${crypto.randomUUID()}&response_type=code&prompt=consent`;
        return Response.redirect(auth, 302);
      }

      if (url.pathname === "/auth/callback") {
        const code = url.searchParams.get("code");
        if (!code) throw new Error("no code");
        const tok = await postJSON("https://auth.atlassian.com/oauth/token", {
          grant_type: "authorization_code",
          client_id: env.ATL_CLIENT_ID,
          client_secret: env.ATL_CLIENT_SECRET,
          code,
          redirect_uri: redirectUri,
        });
        // store tokens in httpOnly cookies, send user back to the app
        const headers = new Headers({ Location: env.APP_URL || "/" });
        headers.append("Set-Cookie", cookie("cttpm_at", tok.access_token, tok.expires_in || 3600));
        if (tok.refresh_token) headers.append("Set-Cookie", cookie("cttpm_rt", tok.refresh_token, 60 * 60 * 24 * 90));
        return new Response(null, { status: 302, headers });
      }

      if (url.pathname === "/api/me") {
        const at = getCookie(request, "cttpm_at");
        if (!at) return json({ connected: false }, 200, cors);
        const sites = await getSites(at);
        return json({ connected: true, sites }, 200, cors);
      }

      if (url.pathname === "/api/projects") {
        const at = getCookie(request, "cttpm_at");
        if (!at) return json({ error: "not connected" }, 401, cors);
        const sites = await getSites(at);
        if (!sites.length) return json({ site: null, projects: [] }, 200, cors);
        const cloudId = sites[0].id;
        const r = await fetch(`https://api.atlassian.com/ex/jira/${cloudId}/rest/api/3/project/search?maxResults=50`, {
          headers: { Authorization: `Bearer ${at}`, Accept: "application/json" },
        });
        const data = await r.json();
        const projects = (data.values || []).map((p) => ({ key: p.key, name: p.name }));
        return json({ site: sites[0].name, projects }, 200, cors);
      }

      if (url.pathname === "/api/read") {
        const board = (url.searchParams.get("board") || "").trim();
        if (!board) return json({ error: "missing ?board=KEY" }, 400, cors);
        let at = getCookie(request, "cttpm_at");
        if (!at) return json({ error: "not connected" }, 401, cors);
        const sites = await getSites(at);
        if (!sites.length) return json({ error: "no Jira sites for this account" }, 404, cors);
        const cloudId = sites[0].id; // first site; a real UI would let the user pick
        const issues = await fetchBoard(at, cloudId, board);
        if (!issues.length) return json({ error: `no issues in ${board}` }, 404, cors);
        const read = await analyze(env, board, issues);
        return json(read, 200, cors);
      }

      return json({ error: "not found" }, 404, cors);
    } catch (e) {
      return json({ error: String(e.message || e) }, 500, cors);
    }
  },
};

async function getSites(accessToken) {
  const res = await fetch("https://api.atlassian.com/oauth/token/accessible-resources", {
    headers: { Authorization: `Bearer ${accessToken}`, Accept: "application/json" },
  });
  if (!res.ok) throw new Error(`accessible-resources ${res.status}`);
  return res.json();
}

async function fetchBoard(accessToken, cloudId, board) {
  const jql = encodeURIComponent(`project = ${board} ORDER BY created ASC`);
  const fields = "summary,status,issuetype,assignee,duedate,parent,priority";
  const api = `https://api.atlassian.com/ex/jira/${cloudId}/rest/api/3/search/jql?jql=${jql}&maxResults=100&fields=${fields}`;
  const res = await fetch(api, { headers: { Authorization: `Bearer ${accessToken}`, Accept: "application/json" } });
  if (!res.ok) throw new Error(`Jira ${res.status}: ${(await res.text()).slice(0, 160)}`);
  const data = await res.json();
  return (data.issues || []).map((i) => ({
    key: i.key, summary: i.fields.summary, type: i.fields.issuetype?.name, status: i.fields.status?.name,
    assignee: i.fields.assignee?.displayName || null, due: i.fields.duedate || null,
    parent: i.fields.parent?.key || null, priority: i.fields.priority?.name || null,
  }));
}

async function analyze(env, board, issues) {
  const today = new Date().toISOString().slice(0, 10);
  const prompt = `You are a sharp Director of Technical Program Management. Today is ${today}.
Below is the LIVE Jira board "${board}" as JSON (real tickets, statuses, owners, due dates, parent links).
Judge whether its status is genuinely on-track ("green") or "watermelon-green" — green outside, red underneath.
Signals: critical-path work with no owner or no date; a parent/status ahead of its children/dependencies; a
"Done" that can't be true given the timeline; near-term due dates untouched; work tied to no objective.

Return ONLY JSON (no fences):
{"overall":0-100,"band":"On track|Watch|At risk|Not credible","verdict":"<=14 words","verdict_sub":"one sentence",
"watermelon":[{"severity":"red|amber|green","title":"short","detail":"one sentence","keys":"issue key(s)"}],
"dimensions":[{"name":"Status honesty","score":0-100},{"name":"RAID hygiene","score":0-100},{"name":"Schedule readiness","score":0-100},{"name":"Ownership","score":0-100},{"name":"Objective linkage","score":0-100}],
"rewrite":{"exec":"5-6 line exec status","eng":"detailed eng status","partner":"short partner note"}}
Every watermelon item MUST cite the real issue key(s). 3-5 items; at least one green if deserved.

BOARD JSON:
${JSON.stringify(issues, null, 1)}`;
  const res = await fetch("https://api.anthropic.com/v1/messages", {
    method: "POST",
    headers: { "content-type": "application/json", "x-api-key": env.ANTHROPIC_KEY, "anthropic-version": "2023-06-01" },
    body: JSON.stringify({ model: MODEL, max_tokens: 2000, messages: [{ role: "user", content: prompt }] }),
  });
  if (!res.ok) throw new Error(`Claude ${res.status}: ${(await res.text()).slice(0, 160)}`);
  const data = await res.json();
  const text = data.content.map((c) => c.text || "").join("");
  return JSON.parse(text.replace(/^```json?/i, "").replace(/```$/, "").trim());
}

// helpers
async function postJSON(u, body) {
  const res = await fetch(u, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(body) });
  if (!res.ok) throw new Error(`token exchange ${res.status}: ${(await res.text()).slice(0, 160)}`);
  return res.json();
}
function cookie(name, val, maxAge) {
  return `${name}=${val}; HttpOnly; Secure; SameSite=Lax; Path=/; Max-Age=${maxAge}`;
}
function getCookie(req, name) {
  const c = req.headers.get("Cookie") || "";
  const m = c.match(new RegExp("(?:^|; )" + name + "=([^;]+)"));
  return m ? m[1] : null;
}
function json(obj, status, cors) {
  return new Response(JSON.stringify(obj), { status, headers: { "content-type": "application/json", ...cors } });
}
