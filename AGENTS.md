# AGENTS.md

## PR review outcomes (common decision rules)

Apply the same outcome rules to human-authored and AI-assisted PRs. Review the actual diff, linked issue, compatibility, tests, documentation, safety and risks on the **current head commit**.

- **`APPROVE`** when the reviewed code has no substantive blocking finding. An optional improvement may be suggested in the approval; do not leave a clean external PR at `COMMENT` solely because of non-blocking polish. Re-evaluate if the head changes.
- **`REQUEST_CHANGES`** for a concrete must-fix correctness, regression, test, compatibility, security, safety or policy finding. Point to the affected code and an observable failure/acceptance condition; re-review after a fix.
- **`COMMENT`** for a question, preliminary/undecided review, or a non-decisional note. For a PR authored by the same GitHub account, GitHub self-approval is unavailable: record review findings honestly instead of manufacturing an independent approval.
- **Approval is not CI or workflow authorization.** A code review may be approved before CI finishes, but `action_required`, pending, failed, stale, skipped required checks or a workflow awaiting an external-contributor run authorization are **not** passing CI. The workflow-run authorization is separate from a PR `APPROVE`.
- **Merge only after all applicable gates.** Check required statuses on the final head, unresolved threads, repository-specific integration/security/independent-review requirements, protected paths and the maintainer's explicit merge decision. AI/bot output is advisory, never human approval or executed-test evidence. An approval never waives a release/publishing gate, permits admin bypass of failing checks, or authorizes automatic merging of security/workflow changes.

This section standardizes review **outcomes**, not branch protection, required reviewer counts, contributor reservations, release cadence or project-specific safety gates.

## Organization PR review standard

Every PR in this and the other participating CUBRID Lab repositories follows the [PR review standard](docs/PR_REVIEW_STANDARD.md): check the automated review results (CodeRabbit, Greptile and, where enabled, CodeQL) and reply to every review comment, including late ones, before merging; get an independent (agent or human) review for library code, public API, CI/publish workflows and release notes; the author does not approve their own PR. Each participating repository adopts it in its own `AGENTS.md` and `CONTRIBUTING.md`; other repository review rules apply in addition, and where one asks for less, the standard applies.

## Pull request preparation and writing

- Before starting, verify the repository's current default branch (`main`), the owning issue/assignee, and existing open or recently merged PRs. Keep one coherent, independently reviewable change; coordinate overlap instead of duplicating work or rewriting a contributor's branch.
- Open ready PRs against the current default branch. A maintainer-approved release/backport or other integration branch is an explicit, documented exception. If work depends on an unmerged PR, keep it local or draft, name the prerequisite, and rebuild/rebase on the updated target after it merges (including squash merges); check the actual diff and rerun applicable final-head checks before requesting review.
- Follow this repository's existing PR title convention. Describe the concrete behavior or outcome in plain English, not a vague update, internal task ID, unexplained acronym, or agent narration.
- Write a concise, self-contained body: problem and before/after behavior, why the approach is needed, focused changes and non-goals, related issue/acceptance criteria and dependencies, and user-facing compatibility/risk when relevant. Use a closing keyword only when the change actually completes its linked issue.
- Report commands actually run, observed results (including failures/skips), applicable versions and final-head CI links; identify unrun checks and remaining limitations. Distinguish offline/mock checks from real system evidence. Never invent test, review, or approval results, or mark pending work complete. Disclose material agent involvement and actual human verification without generated boilerplate.
- For feature proposals, claimed gaps or significant design changes, separate observed behavior from inference. Test the strongest plausible existing alternative or counterexample, using the actual supported environment for environment-dependent claims where feasible. Prefer the least new contract; stop implementation and correct the issue if its premise is disproved.
- For maintainer-directed changes that add a stable public contract, runtime dependency, or material compatibility/support commitment, record the user need, alternatives, continuing maintenance cost and an explicit local product decision before implementation. Triage or green CI is not product approval; research is not implementation authorization. This does not restrict human-led outside contributors from proposing changes under local contribution rules or add a blanket approval gate for ordinary fixes.
- For a bug fix, include the minimal reproduction and a durable regression check when feasible, or explain why not. Report the environment and classify product, upstream/server or environment limitations; do not hide failures through broad skips or suppressions. For claims about another project, link its evidence as context; keep acceptance, validation and ownership local.
- If adding temporary tooling, identify its purpose, owner, local issue, evidence location and removal/review trigger. Prefer one-off manual execution over permanent CI for one-off work; justify new ongoing CI/test cost. Preserve stable supported tools and existing required checks.
- Before readiness and merge, recheck the base, head, focused diff, dependencies, actual CI/review results and unresolved findings. A skipped/stale/rate-limited bot review is not evidence of review. Preserve the repository's existing CI, security, contributor, independent review and release requirements; this guidance adds no new required check or merge authority.

**Verify the PR on GitHub.** Compare the base selector with the repository's
current default branch and inspect Files changed. With GitHub CLI, use
`gh repo view OWNER/REPO --json defaultBranchRef` and
`gh pr view NUMBER --repo OWNER/REPO --json baseRefName,headRefOid,isDraft`.
If the base differs, stop and confirm the documented exception. If the PR is
a draft or a prerequisite is open, wait. Repeat after retargeting or a new
commit and verify the diff, checks and review on the displayed commit.

## Purpose
This repository owns CUBRID Lab's GitHub community-health defaults, organization profile, and their local maintenance. Its `AGENTS.md` is **not inherited by other repositories**. An individual repository's own contributor, engineering, CI, release and security instructions are authoritative for that repository.

## Read First
- `README.md`
- `CONTRIBUTING.md`
- `SECURITY.md`
- `SUPPORT.md`
- `docs/agent-playbook.md`
- `docs/HUMAN_AGENT_COLLABORATION.md` (public community principles; local rules apply)

## Issue, PR, and commit writing

For changes **to this `.github` repository**, follow its [CONTRIBUTING.md](CONTRIBUTING.md). Use clear issue titles, self-contained evidence, focused pull requests and the checks actually configured here. Do not apply local title or triage conventions automatically to another repository. The former [organization writing guide](docs/ISSUE_PR_COMMIT_STANDARD.md) is kept only as historical reference until outstanding links are migrated.

## Working Rules
- Treat this repository as GitHub community defaults, organization profile and template infrastructure, not as authority for product engineering or releases.
- Keep contributor-facing guidance consistent across files.
- When behavior or policy changes, update every affected document in the same change.
- Prefer small edits that preserve existing wording unless a policy change is intentional.

## Development Workflow (this repository)

For work **in this repository**, use the following review and merge process
regardless of whether the change was written by a person or an AI tool.
The local instructions are in
[CONTRIBUTING.md](CONTRIBUTING.md#pull-request-process).

1. **Scope and implementation** — Keep an issue/PR focused. Include tests and
   affected documentation in the PR; explain when documentation does not change.
2. **GitHub CI** — Treat the repository's required GitHub Actions checks as the
   authoritative verification record. Run applicable formatting, lint, tests,
   documentation, security and integration/live checks. Local checks are
   encouraged but do not replace required CI and are not a separate gate.
3. **Code review** — Assess behavior, tests, scope, maintainability and
   security. Optional reviews from Oracle, Copilot, `agent-review` and other AI
   tools are advisory evidence, not required by implementation tool and never a
   substitute for maintainer judgment. Automated review results are still
   checked and every review comment answered, as the
   [PR review standard](docs/PR_REVIEW_STANDARD.md) requires.
4. **Final verification and merge** — Recheck the final PR head and required CI;
   resolve or document actionable findings. The responsible maintainer decides
   whether to merge. An independent maintainer approval is required for
   security-sensitive, release/publishing, or high-impact CI/permission changes,
   where available; never silently weaken existing repository protections.

Avoid mandatory Oracle pre/post reviews, Copilot reviews, fixed AI review-round
budgets or separate approval routes based on the tool used. The independent
review that the [PR review standard](docs/PR_REVIEW_STANDARD.md) requires for
high-impact changes can come from any person or agent that did not write the
change. Existing branch
rulesets, security controls, release safeguards and repository-specific
test commands remain authoritative; changes to those controls need their own
reviewed PR.

## Issue intake and autonomous agent work

These intake instructions describe issues in **this `.github` repository only**.
Other repositories maintain their own issue intake, implementation and approval
rules, using their own `AGENTS.md`, `CONTRIBUTING.md` and GitHub settings.

- **Before filing:** verify the problem against current code, open/recently
  closed issues and overlapping PRs. File a focused, testable issue only in
  the repository whose code or documentation needs to change.
- **Triage:** newly filed issues enter `status: needs triage`. Review validity,
  duplicates, type, scope, readiness and all open issues **in that repository**.
  Confirm one `priority: critical/high/medium/low` and one existing
  `size: XS/S/M/L/XL`, and one `difficulty: beginner/intermediate/advanced`
  when evidence supports the classification. Priority measures urgency, size
  estimates effort, difficulty describes required expertise and correctness risk.
  Read back saved GitHub labels before clearing the triage status. Do not
  automate severity guesses or clear triage based on labels alone.
- **Ownership:** outside human contributors can report or improve unclaimed
  work without preapproval or mandatory self-assignment, including when they direct AI assistance. Autonomous agents, whether internally or externally operated, need issue-specific authorization, an accountable human operator and a verified GitHub assignee before implementation in this repository; coordinate with the owner of any overlapping PR. Newcomer-reserved `good first issue` work is exclusively for human-led contributors, including those who direct AI assistance. Autonomous agents must not claim, comment on, edit, assign, relabel, close, implement, submit PRs for, or otherwise take over or bypass existing newcomer-reserved issues; there are no exceptions, including issue-specific maintainer authorization. Agents may identify and report new newcomer opportunities without taking ownership of them. Do not infer authorization from prospective labels or this organization vision.
- **Implementation:** use the smallest change meeting checked acceptance
  criteria. Do not introduce speculative abstractions, mandatory AI review
  stages, extra CI gates or generic infrastructure for a documentation fix.
- **Completion:** report real checks run, skipped checks and residual risk.
  Required final-head CI and maintainer review decide merge readiness; after
  merge, reconcile only genuinely superseded issues and PRs.

## Validation
- Manually review Markdown rendering and link targets.
- If examples or command snippets change, verify they match this repository's active checks and do not claim authority over other repositories.

## Historical project context

The earlier Performance Loop plan (repository inventory, phase schedule, hero
metric, decision gate and two-person team rules) is kept in the
[Performance Loop archive](docs/PERFORMANCE_LOOP_ARCHIVE.md). It is history, not
guidance: do not take tasks, priorities, versions or performance numbers from it.

## Translation checks in participating repositories (informational)

Each repository owns its own translation policy. Where a repository explicitly uses the `translation-sync`
check, Korean `docs/README.ko.md` is **required-to-sync**: a PR changing the
English README without updating the Korean translation fails the check unless
a maintainer explicitly approves the `translations-deferred` label and records
a follow-up. Other languages (de/hi/ru/zh) are community translations: drift
emits advisory warnings and can be addressed in separate translation PRs.
This policy is based on documentation quality and is not tied to an event date.

## Historical operations notes

The former [operations manual](docs/OPERATIONS.md) describes superseded release and CI practices. Do not use it to publish packages or govern another repository. Changes to release, docs and CI behavior belong in the affected repository's own current instructions and workflows.

## Issue intake and maintainer triage

For issues filed **in this repository**, begin with `status: needs triage`;
`issues: opened` automation marks external submissions. Issue forms also
carry the status, and agents creating issues through `GITHUB_TOKEN` must
explicitly set it on creation because those events may not retrigger Actions.

1. Verify the problem, evidence or unknowns, duplicates (including open PRs),
   scope, issue type, acceptance and actual dependencies; close invalid or
   duplicate requests with a reason.
2. Compare **all open issues in this repository** before assigning relative
   urgency, taking account of current priorities, security, blocked work and
   impact. Explain when another priority must change.
3. Assign one `priority: critical/high/medium/low`, one existing
   `size: XS/S/M/L/XL`, and one `difficulty: beginner/intermediate/advanced`
   only when evidence from the affected code supports the difficulty. Leave
   difficulty unset and record the uncertainty if evidence is insufficient.
   Preserve unrelated labels
   and assignees. Autonomous agents must not relabel existing newcomer-reserved
   issues; human maintainers may classify them without changing the reservation.
   Split overlarge implementation tasks when independently verifiable.
4. Re-fetch actual issue labels and confirm validity, type, priority and size.
   Verify the difficulty if assigned, or the recorded reason it remains unset.
   Remove `status: needs triage` manually only when the overall triage is complete.
   Never let a workflow choose
   priority, close duplicates or clear triage based only on label presence.

These issue-management rules do not change the organization label catalog
or authorize cross-repository master trackers. Every other repository owns
its issue decisions and can adopt the same workflow independently.

## Organization label catalog (explicitly synchronized, not inherited)

Source of truth: [`.github/labels.yml`](.github/labels.yml) — sync with
`python scripts/sync_labels.py`, drift reported weekly by `label-audit`.
Naming: lowercase, spaced-colon prefixes (`priority: high`, `size: S`,
`difficulty: advanced`, `area: packaging`). See [issue difficulty](docs/ISSUE_DIFFICULTY.md)
for the independent classification rubric. Escape-hatch labels (`docs-not-needed`,
`translations-deferred`) share one color. `good first issue` and
`help wanted` are maintainer promises (scoping + mentoring), never
auto-applied. Domain labels are repo-optional `area: ...` only.

## Human-readable communication (for this repository)

Use this rule for text authored or edited by Codex, Claude Code, OpenCode,
ChatGPT, Copilot, or any other agent. It applies to issues, PRs, reviews,
comments, checklists, status updates, commit summaries, release notes,
documentation, presentations, and other maintainer-facing writing.

- Write for a reader unfamiliar with the underlying script, storyboard,
  automation run, or agent plan. Name the actual project, component,
  action, evidence, and location in ordinary, clear language.
- Never use unexplained internal identifiers as reader-facing labels or
  checklist instructions (for example, `H1, P1, C1, K1, F2` or `A1/B1/R1/R2`).
  Do not substitute `P1`/`P2` for repository priority labels.
- When an internal identifier is necessary for accurate cross-reference,
  **describe the subject first**, then add the identifier in context:
  `repository overview (0:20; section 1)`. Use descriptive
  names and timestamps, section titles, or paths wherever practical.
- Use natural, actionable wording. Prefer `Listen to the full narration and
  verify the pronunciation of each project name` to `Maintainer full listen`.
  Avoid compressed task fragments, unexplained acronyms, and generated
  process/status jargon.
- Keep legitimate technical identifiers unchanged in code, tests, structured
  data, logs, specifications, and exact evidence references. Issue numbers,
  filenames, command names, APIs, error codes, and hashes are not prohibited.
  Do not break machine-readable references to improve prose.
- Before publishing, reread the text as a first-time maintainer. It should
  state what happened or needs to happen, why, and where without requiring a
  separate lookup table. Edit an existing editable comment to correct unclear
  wording rather than adding redundant follow-up comments.

The guidance above applies to explanatory writing in **this repository only**.
The former [organization writing standard](docs/ISSUE_PR_COMMIT_STANDARD.md) is
historical and does not govern other repositories or add CI/reviewer gates.

## Report problems you find along the way

When you find a problem outside your current task, do not fix it in the same pull request, and do not leave it only in the chat. File an issue in the repository whose files must change.

1. **Ask once, before the first issue.** Ask the person you work with whether you may file the problems you find in this task as issues from their account. A yes covers the whole task. If they already asked you to file issues, do not ask again.
2. **Check that it is real.** Open the file on the current default branch of the repository that owns it. For a template or workflow, show a case where the result is wrong. A claim about how CUBRID behaves needs a real server: run it with `make try` and `make csql` in a cubrid-lab repository that has these commands, for example a driver.
3. **Search for duplicates.** Look at open and closed issues and pull requests, including merged ones. If it is already open, show the person that link instead. If a fixed problem is back, file a new issue that links the old one.
4. **File it and show the link.** Say where the problem is, what you expected and what you saw. Say that an AI agent found it, and how you checked it.

Show a draft instead of filing when the person has not said yes or when you could not check it. Mark what you did not check as "not verified". If nobody can answer, put the draft in your final report.

- Worth an issue: a broken link, wrong guidance, or a workflow or template that does not do what its text says. Style preferences, guesses and general refactoring ideas are not.
- When the cause is in CUBRID itself or in another project outside cubrid-lab, show the person a draft instead of filing it. Those projects have their own process.
- File at most three issues per task, the ones that affect users most. List the others in your final report.
- Never put a vulnerability in a public issue; follow [SECURITY.md](SECURITY.md).
- Leave out passwords, connection details, and private data.

## Verify before you claim

- Say "checked", "fixed" or "works" only for what you ran or opened in the current task. Give the commit, the command and its output, or the page you looked at.
- Before you describe another repository, for example its version, support or behavior, open that repository's current default branch. Do not rely on text that is already here.
- For a change that people see, look at the rendered result, not only at the source.
- For anything that you did not check, write "not verified" and why.
