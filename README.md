# <Project name>

<!-- TODO: one-line pitch. -->

## Links

| | |
|---|---|
| Test site (updates when a change is merged into `dev`) | _TODO_ |
| Live site (updates only when everyone approves) | _TODO_ |
| Project brief (start here) | [`PROJECT_BRIEF.md`](PROJECT_BRIEF.md) |
| Feedback | Discord `#<project>-feedback` or GitHub Issues |

## What it is

<!-- TODO: 2-3 sentences. -->

New project from this template? Start with [`SETUP.md`](SETUP.md).

## Run locally

```bash
cp .env.example .env.local   # fill in values locally, never commit .env files
npm install
npm run dev
```

## How to contribute

1. Read [`PROJECT_BRIEF.md`](PROJECT_BRIEF.md) and [`AGENTS.md`](AGENTS.md).
2. One task per branch, off `dev`: `feat/<name>`, `fix/<name>`, `docs/<name>` or `chore/<name>`.
3. Open a PR into `dev`. CI must pass and one other person approves.
4. Going live is a PR from `dev` into `main`. Run [`RELEASE_CHECKLIST.md`](RELEASE_CHECKLIST.md) first. Everyone must approve.
5. Add a plain "what's new" line to [`CHANGELOG.md`](CHANGELOG.md) and update the brief.

Full flow, versioning, and release rules: [Hive Mind engineering guide](https://github.com/hive-mind-hq/.github/blob/main/CONTRIBUTING.md).
