#!/usr/bin/env python3
"""Production approval gate.

A production deploy may only run if the commit that landed on the production
branch came from a merged pull request that EVERYONE (except the PR author)
approved. Otherwise the deploy is skipped, a job summary explains why, and a
plain-language heads-up goes to the project's Discord deploys channel.

Usage (in a workflow, after checkout):
  python3 .github/scripts/prod-approval-gate.py check
  python3 .github/scripts/prod-approval-gate.py notify-success

Local dry run (no Discord post, no workflow outputs):
  python3 .github/scripts/prod-approval-gate.py check --dry-run \
      --repo hive-mind-hq/<project> --sha <sha> --branch main

Environment (set by the workflow): GITHUB_REPOSITORY, GITHUB_SHA, BRANCH,
GH_TOKEN (used by the gh CLI), DISCORD_DEPLOYS_WEBHOOK, GITHUB_OUTPUT,
GITHUB_STEP_SUMMARY, RUN_URL. Nothing secret is ever printed.

Fails closed: if GitHub's API can't be read, the step fails and nothing deploys.
"""
import argparse
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request

# Everyone who must approve (the three org members: qchay, bobbyfeeno, swervehtx).
# Hardcoded on purpose: the Actions token can't list private org members.
# The PR author is removed from this list (authors can't approve their own PR).
MEMBERS = ["qchay", "bobbyfeeno", "swervehtx"]

# Review states that count as a person's opinion. COMMENTED/PENDING are ignored.
# A person's LATEST such review must be APPROVED. DISMISSED as the latest = not approved.
OPINION_STATES = {"APPROVED", "CHANGES_REQUESTED", "DISMISSED"}


def gh_api(path):
    """GET a GitHub API path with the gh CLI (handles auth + paging). Returns a list or dict."""
    out = subprocess.run(
        ["gh", "api", "--paginate", "--slurp", path],
        check=True, capture_output=True, text=True,
    ).stdout
    data = json.loads(out)
    # --slurp wraps each page in an outer list; flatten pages of arrays.
    if data and all(isinstance(p, list) for p in data):
        return [item for page in data for item in page]
    return data[0] if len(data) == 1 else data


def find_merged_pr(pulls, sha, branch):
    """The PR that produced this exact commit on this branch, or None."""
    for pr in pulls:
        if (
            pr.get("merged_at")
            and (pr.get("base") or {}).get("ref") == branch
            and pr.get("merge_commit_sha") == sha
        ):
            return pr
    return None


def evaluate(pr, reviews, members=MEMBERS):
    """Pure decision. Returns (allowed, reason, missing, author)."""
    if pr is None:
        return False, "no_pr", list(members), None
    author = (pr.get("user") or {}).get("login", "")
    required = [m for m in members if m.lower() != author.lower()]
    latest = {}
    for review in sorted(reviews, key=lambda r: r.get("submitted_at") or ""):
        state = review.get("state")
        login = ((review.get("user") or {}).get("login") or "").lower()
        if state in OPINION_STATES and login:
            latest[login] = state
    missing = [m for m in required if latest.get(m.lower()) != "APPROVED"]
    if missing:
        return False, "missing_approvals", missing, author
    return True, "approved", [], author


def names(logins):
    return ", ".join(logins) if logins else "nobody"


def alert_text(reason, missing, pr_number, run_url):
    if reason == "no_pr":
        body = (
            "Heads up: a change went straight into the live branch without a pull request, "
            "so the live site was NOT updated. It needs a pull request approved by "
            f"{names(missing)}."
        )
    else:
        body = (
            "Heads up: a change was merged into the live branch without everyone's approval, "
            f"so the live site was NOT updated. Approvals still needed from: {names(missing)}."
        )
    tail = f" (pull request #{pr_number})" if pr_number else ""
    link = f" Details: {run_url}" if run_url else ""
    return body + tail + link


def post_discord(text, dry_run):
    hook = os.environ.get("DISCORD_DEPLOYS_WEBHOOK", "")
    if dry_run:
        print(f"[dry-run] would post to Discord: {text}")
        return
    if not hook:
        print("::warning::DISCORD_DEPLOYS_WEBHOOK is not set; no Discord message was sent.")
        return
    body = json.dumps({"content": text, "allowed_mentions": {"parse": []}}).encode()
    req = urllib.request.Request(
        hook, data=body, method="POST",
        headers={"Content-Type": "application/json", "User-Agent": "approval-gate (1.0)"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            print(f"discord http={resp.status}")
    except urllib.error.HTTPError as exc:
        print(f"::warning::Discord post failed with http {exc.code}")
    except Exception as exc:  # never fail the gate over a chat message
        print(f"::warning::Discord post failed: {type(exc).__name__}")


def write_file(env_name, text, dry_run):
    path = os.environ.get(env_name)
    if path and not dry_run:
        with open(path, "a", encoding="utf-8") as fh:
            fh.write(text)
    elif dry_run:
        print(f"[dry-run] would write to {env_name}:\n{text}")


def cmd_check(args):
    repo, sha, branch = args.repo, args.sha, args.branch
    run_url = os.environ.get("RUN_URL", "")
    pulls = gh_api(f"repos/{repo}/commits/{sha}/pulls")
    pr = find_merged_pr(pulls, sha, branch)
    reviews = gh_api(f"repos/{repo}/pulls/{pr['number']}/reviews") if pr else []
    allowed, reason, missing, author = evaluate(pr, reviews)

    print(f"commit {sha[:7]} on {branch}: PR={'#%s' % pr['number'] if pr else 'none'} "
          f"author={author} decision={'DEPLOY' if allowed else 'SKIP'} reason={reason} missing={missing}")

    if allowed:
        summary = (
            "### Production approval gate: passed\n"
            f"Commit `{sha[:7]}` came from pull request #{pr['number']}, "
            "approved by everyone else. Deploying to the live site.\n"
        )
    else:
        why = (
            "this commit did not come from a merged pull request"
            if reason == "no_pr"
            else f"approvals are still needed from: {names(missing)}"
        )
        summary = (
            "### Production deploy SKIPPED (not failed)\n"
            f"The live site was **not** updated: {why}.\n\n"
            "Rule: the live site only updates when everyone has approved the pull request "
            "into the live branch. Get the missing approvals, then merge again.\n"
        )
        print(f"::warning::Live site NOT updated: {why}")
        post_discord(alert_text(reason, missing, pr["number"] if pr else None, run_url), args.dry_run)

    write_file("GITHUB_STEP_SUMMARY", summary, args.dry_run)
    write_file("GITHUB_OUTPUT", f"allowed={'true' if allowed else 'false'}\n", args.dry_run)
    return 0


def cmd_notify_success(args):
    post_discord("Live site updated, approved by everyone.", args.dry_run)
    return 0


def main():
    p = argparse.ArgumentParser()
    p.add_argument("command", choices=["check", "notify-success"])
    p.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY"))
    p.add_argument("--sha", default=os.environ.get("GITHUB_SHA"))
    p.add_argument("--branch", default=os.environ.get("BRANCH") or os.environ.get("GITHUB_REF_NAME"))
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()
    if args.command == "check" and not (args.repo and args.sha and args.branch):
        p.error("repo, sha and branch are required")
    return cmd_check(args) if args.command == "check" else cmd_notify_success(args)


if __name__ == "__main__":
    sys.exit(main())
