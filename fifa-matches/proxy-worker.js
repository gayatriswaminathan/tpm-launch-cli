// Cloudflare Worker — CORS proxy for football-data.org
// (validated & hardened by the ai-engineer agent)
//
// WHY THIS EXISTS: football-data.org sends no CORS headers, so a browser can't call it
// directly ("Failed to fetch"). This worker sits in between: it holds your token
// server-side, adds CORS headers, and edge-caches responses so all your users collapse
// onto ONE upstream call per cache window (the free tier is only 10 requests/MINUTE,
// shared across everyone — caching is what keeps you under it).
//
// EASIEST DEPLOY (no CLI):
//   Option A — val.town (fastest for non-developers):
//     1. Sign up at val.town (Google/GitHub login)
//     2. New → "HTTP val", paste this code, put the token in its secrets UI
//     3. Save → copy the generated URL
//   Option B — Cloudflare Workers (no CLI, and the edge cache below works for free):
//     1. dash.cloudflare.com → Workers & Pages → Create → Workers → Create Worker → Deploy
//     2. Edit code → paste this whole file → Deploy
//     3. Copy the https://<name>.<subdomain>.workers.dev URL
//   Then in the app: Data → Proxy URL → paste it → Load live data.
//
// The token is your free read-only football-data.org token. Rotate anytime.

const TOKEN = "d64d0b98789848389a6231602222a23f";

export default {
  async fetch(request) {
    const cors = {
      "Access-Control-Allow-Origin": "*",
      "Access-Control-Allow-Headers": "*",
      "Access-Control-Allow-Methods": "GET, OPTIONS",
    };
    if (request.method === "OPTIONS") return new Response(null, { status: 204, headers: cors });
    if (request.method !== "GET") return new Response("Method not allowed", { status: 405, headers: cors });

    const url = new URL(request.url);
    const target = "https://api.football-data.org/v4" + url.pathname + url.search;

    // Edge cache: slow-changing data 60s, match detail 20s. Collapses many users → 1 upstream call.
    // (cf.cacheTtl only applies to hosts NOT on Cloudflare — football-data.org qualifies.)
    const ttl = url.pathname.endsWith("/matches") || url.pathname.endsWith("/standings") ? 60 : 20;

    const upstream = await fetch(target, {
      headers: { "X-Auth-Token": TOKEN },
      cf: { cacheTtl: ttl, cacheEverything: true },
    });

    const body = await upstream.text();
    return new Response(body, {
      status: upstream.status,
      headers: {
        ...cors,
        "content-type": upstream.headers.get("content-type") || "application/json",
      },
    });
  },
};
