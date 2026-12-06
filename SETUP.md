# Setup (after "Use this template")

1. **Branches:** create `dev` from `main` and make `dev` the default branch.
2. **Deploy settings:** in `.github/workflows/cloudflare-pages.yml`, set `PROJECT_NAME`, `OUTPUT_DIR` and (optional) `APP_TITLE`.
3. **Secrets** (repo Settings > Secrets and variables > Actions):
   - `CLOUDFLARE_API_TOKEN`: a token with Account > Cloudflare Pages > Edit
   - `CLOUDFLARE_ACCOUNT_ID`
   - `DISCORD_DEPLOYS_WEBHOOK`: a webhook for the project's deploys channel
4. **Approvers:** if the team changes, update `MEMBERS` in `.github/scripts/prod-approval-gate.py`.
5. **Fill in** `PROJECT_BRIEF.md`, `AGENTS.md` (§1–3) and `RELEASE_CHECKLIST.md`.
6. **Discord:** add `#<project>`, `#<project>-feedback` (forum), `#<project>-agents` and `#<project>-deploys`, and a line in #projects.

Sites: `dev` → `https://dev.<project>.pages.dev` (test), `main` → `https://<project>.pages.dev` (live, everyone approves), PRs → preview links.
