# Pull request review standard

Adopted by maintainer decision on 2026-12-08 for every pull request in these
CUBRID Lab repositories:

`.github`, `brand`, `cubrid-benchmark`, `cubrid-client`,
`cubrid-cookbook-python`, `cubrid-cookbook-typescript`, `cubrid-go`,
`cubrid-kubernetes-operator`, `cubrid-lab.github.io`, `cubrid-mcp-server`,
`cubrid-rs`, `drizzle-cubrid`, `gorm-cubrid`, `pycubrid`, `sea-orm-cubrid`,
`showcase` and `sqlalchemy-cubrid`.

The review requirements in sections 1–4 do not cover the `cubrid` fork or private repositories unless locally adopted. The [branch-coordination rule](#branch-targeting-and-dependent-pull-requests) below applies to all CUBRID Lab repositories, including those otherwise excluded from the review standard.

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

## Branch targeting and dependent pull requests

Maintainer decision (2026-12-31): this branch-coordination rule applies to
every CUBRID Lab repository, including the engine fork and infrastructure
repositories, without extending the other review sections to repositories
that have not adopted them. Local upstream, release, security and CI rules
stay in force.

- Before starting work, read the repository's actual default branch and
  current instructions; check linked issues, assignments and open PRs for
  overlap. Start a focused change from the latest intended integration branch.
- Ready-for-review PRs target the actual default branch (for example, `main`
  or the engine fork's `develop`), not another unmerged feature branch.
  A maintainer-approved release, backport or other integration branch is a
  legitimate exception: explain the target and verify that applicable CI and
  reviews run for it. Never change the branch merely to bypass a review.
- If a change depends on an unmerged PR, keep local work or mark the dependent
  PR as draft and explicitly name the prerequisite. Do not request final
  review, merge or treat its checks as final until the prerequisite is merged.
  Rebuild or rebase onto the updated integration branch (after a squash merge,
  check the actual diff rather than merely changing the base). Retain only
  the intended change, review the new head and rerun applicable checks.
- Split independently testable work and coordinate overlapping changes before
  implementation. Do not overwrite an external contributor's branch or close
  legitimate parallel work as a duplicate without a verified maintainer
  disposition. Do not duplicate already merged work.
- Before requesting review and again before merge, verify the actual base, head,
  intended changed files, dependency disposition, final-head CI and automated
  review result. A skipped, stale or rate-limited review is not evidence of
  review. Request a fresh review when appropriate and record any remaining
  limitation under the existing review and merge policy. No new required
  check, bot setting, or exception to existing protections is introduced.

### Checking the actual target

Use the repository's **current** default branch. In the GitHub UI, compare
the base selector with the repository default and inspect **Files changed**.
With GitHub CLI and jq, run the following in Bash after setting `repo` to
`OWNER/REPOSITORY` and `number` to the PR number. This read-only check returns
nonzero for a draft, a different base or missing data. A different target
needs a maintainer to confirm the exception and its applicable checks.

```bash
set -euo pipefail
: "${repo:?set repo}" "${number:?set number}"
default=$(gh repo view "$repo" --json defaultBranchRef --jq '.defaultBranchRef.name')
gh pr view "$number" --repo "$repo" --json baseRefName,headRefOid,isDraft |
  jq -e --arg target "$default" '
    . as $pr | {baseRefName, headRefOid, isDraft, expected: $target},
    (($target != "" and $target != "null") and
     ($pr.baseRefName == $target) and ($pr.isDraft == false) and
     ($pr.headRefOid | type == "string" and length > 0))'
```

Repeat after a base change or new commit. Check the named prerequisite,
diff, CI and reviews against the displayed head separately. A matching
target alone cannot detect unrelated commits after a squash merge.

## PR writing quality

Keep the branch-coordination rule and the practical writing instructions in each participating repository's own `AGENTS.md` and `CONTRIBUTING.md`; a link alone is not sufficient because these files are not inherited. Keep the existing local title syntax, test and release policy. The central fallback PR template and any local template should prompt authors to explain the concrete before/after behavior, motivation, scope/non-goals, linked issue and dependencies, observed tests and limitations, and material agent involvement. Include only relevant sections; do not invent results, repeat boilerplate, or suggest that review and CI have occurred when they have not. Use closing keywords only for satisfied acceptance criteria. This is guidance, not a new mandatory CI gate.

Transfer these lessons from Python development to other languages without copying Python-specific commands, compatibility promises, CI matrices or release schedules. Verify the problem premise and strongest existing alternative before implementing feature proposals; stop if the premise is disproved. Keep stable API/dependency/support decisions separate from technical CI checks and record explicit local product decisions for maintainer-directed work; external human-led proposals remain welcome. Prefer minimal reproduction and permanent regression coverage, truthful environment-specific evidence, local acceptance, and time-bounded temporary tooling. Avoid new recurring CI jobs for one-off work. When this common rule changes, update the repository-local copies through reviewed PRs and track any exceptions explicitly; merging only the central file is not propagation.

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
