# ADR 0001: Record decisions in the repo

- **Status:** Accepted
- **Date:** 2026-12-04
- **Decided by:** @qchay

## Context

The team is a few people, each using a different AI agent (Grok Bot, Claude, ChatGPT/Codex, Cursor). Each agent has its own private context, and decisions often happen in Discord. Without a shared record, agents reopen settled questions or contradict each other.

## Decision

Record decisions in the repo:
- Short decisions go in the decisions summary table in `docs/context.md`.
- Big or hard-to-reverse decisions get an ADR in `docs/decisions/NNNN-short-title.md`, using the format below.
- Decisions made in Discord are copied here through a PR.

## Consequences

- Every agent starts from the same context.
- Changing a decision means a new ADR that supersedes the old one, not editing history.

## ADR template

```markdown
# ADR NNNN: Title

- **Status:** Proposed | Accepted | Superseded by ADR NNNN
- **Date:** YYYY-MM-DD
- **Decided by:** @handle

## Context
What problem or question led to this?

## Options considered
1. Option A: pros / cons
2. Option B: pros / cons

## Decision
What we chose.

## Consequences
What gets easier, what gets harder, what to watch.
```
