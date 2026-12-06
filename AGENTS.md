# AGENTS.md

Read the org rulebook first and follow it: [Hive Mind rulebook](https://github.com/hive-mind-hq/.github/blob/main/AGENTS.md). If anything conflicts, the rulebook wins.

This file is only the project-specific rules for a new repo started from this template. New repo? See [`SETUP.md`](SETUP.md). Start with [`PROJECT_BRIEF.md`](PROJECT_BRIEF.md). Longer history: [`docs/context.md`](docs/context.md). `CLAUDE.md`, `.cursor/rules/`, and `.github/copilot-instructions.md` point here for project-only rules.

## 1. Project summary

<!-- TODO: 2-4 lines. What it is, who it's for, current stage (Idea / Exploring / Building / Live). -->
- **What:** _TODO_
- **Stage:** _TODO_
- **Live (production, `main`):** _TODO link_
- **Staging (dev build, `dev`):** _TODO link_
- **Feedback:** Discord `#<project>-feedback` or GitHub Issues

## 2. Stack

<!-- TODO: fill in. -->
- Framework: _TODO (e.g. Next.js)_
- Language: _TODO (e.g. TypeScript)_
- Styling: _TODO_
- Data / backend: _TODO_
- Hosting: Cloudflare Pages (`.github/workflows/cloudflare-pages.yml`). Test site from `dev`, live site from `main`. The live deploy runs `.github/scripts/prod-approval-gate.py` and skips unless everyone approved.

## 3. Commands

<!-- TODO: adjust to the real scripts in package.json. -->
```bash
npm install        # setup
npm run dev        # run locally
npm run lint       # lint
npm test           # tests
npm run build      # production build
```

## 4. Before you start

1. Read the rulebook, this file, and `PROJECT_BRIEF.md`.
2. Check `docs/decisions/` for settled choices. Don't reopen them without new evidence.
3. `git fetch && git checkout dev && git pull`, then branch: `git checkout -b feat/<short-name>` (or `fix/`, `chore/`).

## 5. Branch flow

- Build every feature on your own short branch made from `dev` (for example `feat/<name>` or `feature/<name>`; also `fix/`, `chore/`, `docs/`).
- Pull the latest `dev` in before you open a pull request.
- Open the pull request **into `dev`**.
- `dev` must always work. That's the test site.
- `main` (the live site) only gets `dev` when everyone is happy.
- Keep branches small and merge within a few days.
- Each branch gets its own preview link for testing.

This repo also: `hotfix/*` branches come off `main`. Feature PRs: squash-merge. Releases and hotfixes into `main`: merge commit.
- PR title uses a Conventional Commit prefix (`feat:`, `fix:`, `chore:`, `docs:`, `refactor:`, `test:`, `ci:`). Fill in the PR template and link the issue (`Closes #n`).

## 6. Coding conventions

<!-- TODO: adjust per project. -->
- Match the existing style. Run lint and format before pushing.
- TypeScript: no `any` without a reason. Keep types close to the data they describe.
- Small, focused commits and PRs. One concern per PR.
- Name things clearly. Comments explain *why*, not *what*.
- Add or update tests for changed behavior when the project has tests.

## 7. Definition of done

- [ ] Works on the preview link
- [ ] Someone other than the author clicked through it
- [ ] `npm run lint`, `npm test`, `npm run build` pass (where they exist); CI green
- [ ] No secrets or personal info in the diff
- [ ] `PROJECT_BRIEF.md` updated (status, decisions, what's next)
- [ ] Issue / feedback post linked and updated

## 8. Keep shared context current

- Changed the project status? Update `PROJECT_BRIEF.md`.
- Made or learned of a decision (including one made in Discord)? Add a line to the decisions log in `PROJECT_BRIEF.md`, and write an ADR in `docs/decisions/` for big ones.
- Resolved or found an open question? Update `PROJECT_BRIEF.md`.
- Do these updates in the same PR as the work, or a `docs/` PR.
