# <Project name>

<!-- TODO: one-line pitch. -->

## Links

| | |
|---|---|
| Live (production) | _TODO_ |
| Staging (dev build) | _TODO_ |
| Feedback | Discord `#<project>-feedback` or GitHub Issues |

## What it is

<!-- TODO: 2-3 sentences. -->

## Run locally

```bash
cp .env.example .env.local   # fill in values from Vercel, never commit .env files
npm install
npm run dev
```

## How to contribute

1. Read [`AGENTS.md`](AGENTS.md) (rules for agents and people) and [`docs/context.md`](docs/context.md) (status and decisions).
2. Branch off `dev`: `feat/<name>`, `fix/<name>`, or `chore/<name>`.
3. Open a PR into `dev`. CI must pass and 1 review is needed.
4. Releases go `dev` → `main` by a release PR with a human approval.

Full flow, versioning, and release rules: [Hive Mind engineering guide](https://github.com/hive-mind-hq/.github/blob/main/CONTRIBUTING.md).
