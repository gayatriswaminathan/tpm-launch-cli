# Push to git + host the page (run in Terminal)

I can't run Terminal from here this session, so here are the exact commands. Copy-paste the block that matches your situation.

## 1. Open Terminal in the project folder

```bash
cd "/Users/gayatriswaminathan/Documents/Claude/Projects/Technical Project Manager"
```

## 2a. If this folder is NOT a git repo yet

```bash
git init
git add .
git commit -m "TPM CLI: launch-risk tool, spec, story page, and posts"
```

Then create the GitHub repo and push. Easiest with the GitHub CLI (`gh`):

```bash
gh repo create tpm-launch-cli --public --source=. --push
```

No `gh`? Create an empty repo at github.com/new (name it `tpm-launch-cli`), then:

```bash
git branch -M main
git remote add origin https://github.com/YOURNAME/tpm-launch-cli.git
git push -u origin main
```

## 2b. If it IS already a git repo with a remote

```bash
git add .
git commit -m "Add TPM CLI, spec, story page, Substack + LinkedIn posts"
git push
```

## 3. Host the story page for free (GitHub Pages)

1. Go to your repo on github.com.
2. Settings, then Pages (left sidebar).
3. Under "Build and deployment", Source = "Deploy from a branch".
4. Branch = `main`, folder = `/ (root)`. Save.
5. Wait about a minute. Your page goes live at:

```
https://YOURNAME.github.io/tpm-launch-cli/tpm-launch-story.html
```

That is the public URL to put in your LinkedIn first comment and your Substack.

## Faster, no-git option (drag and drop)

If you just want the page live in 60 seconds without git:
- Go to app.netlify.com/drop and drag `tpm-launch-story.html` onto it. You get an instant public URL.
- Or do the same at vercel.com.

## What is in this repo

```
tpm-launch-story.html     the article/landing page ("Why a TPM is shipping a CLI instead of slides")
substack-article.md       long-form version for Substack
linkedin-post.md          the LinkedIn caption + first comment
SPEC-jira-pp-cli.md        the build spec for the production version
tpm-pp-cli/                the working Python CLI (run it: python3 tpm_pp_cli.py sync)
tpm-printing-press.html    the earlier interactive terminal demo
```

Tip: before pushing, you may want to remove or keep `tpm-printing-press.html` depending on whether you want the terminal demo public too.
