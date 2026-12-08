# Pull request review standard

Adopted by maintainer decision on 2026-12-08 for every pull request in these
CUBRID Lab repositories:

`.github`, `brand`, `cubrid-benchmark`, `cubrid-client`,
`cubrid-cookbook-python`, `cubrid-cookbook-typescript`, `cubrid-go`,
`cubrid-kubernetes-operator`, `cubrid-lab.github.io`, `cubrid-mcp-server`,
`cubrid-rs`, `drizzle-cubrid`, `gorm-cubrid`, `pycubrid`, `sea-orm-cubrid`,
`showcase` and `sqlalchemy-cubrid`.

It does not cover the `cubrid` fork or private repositories.

This page is not inherited automatically. Each participating repository adopts
the standard in its own `AGENTS.md` and `CONTRIBUTING.md`, with a short
summary of the rules and a link to this page for the details.

The standard adds review steps. A repository rule that asks for more still
applies; where a repository rule asks for less, this standard applies. For
example, an exception that lets a PR merge without a submitted human approval
still needs the independent review in section 3, which an agent can provide.
Branch protection, required
checks, required reviewer counts, release gates and the
[PR review outcomes](../AGENTS.md#pr-review-outcomes-common-decision-rules)
(`APPROVE`, `REQUEST_CHANGES`, `COMMENT`) stay as each repository defines them.

## 1. Check automated review results (every PR)

Before merging, look at what each automated reviewer reported on the
**final head commit**. This includes CodeRabbit, Greptile, CodeQL where it is
enabled, and any
other code-scanning or review bot the repository runs.

- **Read the result, not only the status.** A green `CodeRabbit` status does
  not prove that a review happened. CodeRabbit also reports success when it
  skips a review or hits a rate limit, and by default an errored review ends as
  neutral. Open the review summary and comments. If a review was skipped,
  failed or covers an older commit, say so in the PR and request a new review
  where appropriate.
- **CodeQL and other code scanning:** fix each new alert, or dismiss it in
  code scanning with a stated reason.
- **Automated output is advisory.** It never counts as an approval or as
  evidence that tests ran, and a finding can be declined with a reason.

## 2. Reply to every review comment, including late ones

Reply to every review comment before merging: inline comments, review
summaries that raise findings, and comments from bots and from people. A reply
to a finding states one of the following:

- **Fixed:** name the commit that fixes it.
- **Declined:** explain why the change is not needed or is wrong.
- **Deferred:** link the follow-up issue.

A comment that asks a question or makes a note without requesting a change
gets an answer.

Resolve the thread after replying when you have permission to do so.

Comments that arrive late, such as after an approval or after a new push, need a
reply before merge in the same way. If a comment arrives after the PR is
merged, reply anyway and open a follow-up issue or PR when the finding is
valid.

## 3. Independent review for high-impact changes

Changes in the following areas also need an **independent review** by a
person or agent that did not write the change:

- **Library code:** code that is published or consumed as a package, such as
  drivers, dialects, ORM adapters, the client library, the MCP server and the
  Kubernetes operator.
- **Public API:** exported functions and types, configuration keys,
  command-line options, wire-protocol behavior, and custom resource schemas.
- **CI and publish workflows:** `.github/workflows/**`, release automation and
  package-publishing configuration.
- **Release notes:** curated `CHANGELOG` entries, release PRs and GitHub
  release text.

If you are unsure whether a change is in scope, treat it as in scope.

An independent review works from the diff and the linked issue, not from the
author's summary. It records the outcome on the PR as a review or comment that
names the reviewer and the head commit reviewed. An agent review counts as
independent only when it runs separately from the session that wrote the
change. Automated review bots (section 1) do not replace this review.
GitHub's own required-approval rules still count only the approvals GitHub
accepts.

## 4. The author does not approve their own PR

The author of a change, including an agent acting for the author in the
same session, does not approve it or count as its independent reviewer.
When the author and reviewer share a GitHub account, GitHub cannot record an
approval. In that case the reviewer posts its findings as a `COMMENT` and
does not claim approval.

## Merge checklist

- [ ] Automated review results on the final head were read; skipped, failed or
      stale reviews are noted.
- [ ] Every review comment, including late ones, has a reply: fixed, declined
      or deferred for a finding, or an answer to a question.
- [ ] New code-scanning alerts are fixed or dismissed with a reason.
- [ ] For library code, public API, CI/publish workflows or release notes: an
      independent review of the final head is recorded on the PR.
- [ ] The author did not approve their own PR.
- [ ] The repository's own required checks and rules are satisfied.

## Review bot configuration

CodeRabbit and Greptile are installed for the organization and review pull
requests automatically. CodeRabbit skips draft PRs by default, so check that
a review exists once a draft is marked ready. This standard is applied by the
people and agents who review PRs, not by bot settings, and no repository needs
a configuration file to follow it.

A repository `.coderabbit.yaml` replaces CodeRabbit's organization-level
configuration for that repository unless it sets `inheritance: true`, and a
repository `greptile.json` or `.greptile/` folder overrides the Greptile
dashboard defaults. Add one only for a real repository-specific need, through
a reviewed PR.
