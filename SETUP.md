# Setup (after "Use this template")

1. **Branches:** create `dev` from `main` and make `dev` the default branch. After that: every feature is a short branch off `dev` (for example `feat/<name>`); pull the latest `dev` in before opening a PR; open the PR into `dev`; `dev` must always work; `main` (live) only gets `dev` when everyone is happy. Keep branches small and merge within a few days. Each branch gets its own preview link.
2. **Deploy settings:** in `.github/workflows/cloudflare-pages.yml`, set `PROJECT_NAME`, `OUTPUT_DIR` and (optional) `APP_TITLE`.
3. **Secrets** (repo Settings > Secrets and variables > Actions):
   - `CLOUDFLARE_API_TOKEN`: a token with Account > Cloudflare Pages > Edit
   - `CLOUDFLARE_ACCOUNT_ID`
   - `DISCORD_DEPLOYS_WEBHOOK`: a webhook for the project's agents channel
4. **Approvers:** if the team changes, update `MEMBERS` in `.github/scripts/prod-approval-gate.py`.
5. **Fill in** `PROJECT_BRIEF.md`, `AGENTS.md` (§1–3) and `RELEASE_CHECKLIST.md`.
6. **Discord:** give the project its own category with emoji-prefixed channels, named like `📌・<project>-overview`: 📌 `#<project>-overview` (read-only; hub pinned and kept up to date by qchaybot), 💬 `#<project>-chat` (people), 📝 `#<project>-feedback` (forum; tags: Bug, Idea, UX, Question, Agreed, Claimed, Building, Done, Not doing) and 🤖 `#<project>-agents` (bots; the deploy webhook goes here). Add a row in #projects and a Project option on the [Hive Mind Board](https://github.com/orgs/hive-mind-hq/projects/2).

Sites: `dev` → `https://dev.<project>.pages.dev` (test), `main` → `https://<project>.pages.dev` (live, everyone approves), PRs → preview links.
