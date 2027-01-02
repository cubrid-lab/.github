# Contributing to CUBRID Lab

Thank you for contributing to CUBRID Lab. This repository maintains the organization's GitHub community defaults and public profile. GitHub can use supported community files as fallbacks where a project has no local version, but **engineering policies and agent instructions here are not inherited**. Always use the target project's own contribution, test and release requirements.


## Human–Agent collaboration

Read the [Human–Agent Open Source vision](docs/HUMAN_AGENT_COLLABORATION.md). We welcome human-only and human-directed AI-assisted contributions without requiring any specific tool. Autonomous agent work is also welcome where the owning repository explicitly permits it, with an accountable human operator and issue-specific authorization. Respect active assignments and newcomer opportunities; `good first issue` is exclusively for human-led contributors, without exceptions for autonomous agents. This public vision does not automatically enable autonomous work in another repository.

## Share improvement ideas and credit problem discovery

We welcome observations from people **using** CUBRID Lab projects, not only PRs
implementing prewritten issues. Confusing onboarding, unclear documentation,
missing test cases, unexpected behavior, accessibility concerns, and rough
edges are all useful reports. Select **Improvement Idea** from the
[repository's New issue chooser](https://github.com/cubrid-lab/.github/issues/new/choose)
when this repository owns the problem. A short observation is enough; you do
not need to know the root cause, propose code, or write acceptance criteria.
Other repositories inherit the organization form only when they do not have
their own issue templates.

Search for an existing report when practical and avoid posting passwords,
customer information, private logs, or vulnerability details. Maintainers
triage duplicates and establish evidence, priority, scope, and completion
criteria **before** authorizing implementation. Filing a proposal is not
approval for a new API, release, security, or feature scope. Where a project's
rules permit a small, self-contained documentation or bug-fix PR directly,
**do not create a separate issue solely as a prerequisite**. Existing
repository-specific ownership and safety rules remain in effect.

**Credit discovery as well as implementation.** When a reported problem leads
to a PR, reviewers should link the original issue and acknowledge its
verified reporter as a **reporter**, separate from the code author or reviewer.
For curated release notes, credit verified implementation contributors using
the owning project's established rules; mention a verified issue reporter
separately when relevant and permitted (for example, `reported by @handle`),
never by mislabeling them as the implementation author. Do not invent
attribution, infer a person's identity from an account name, or add compulsory
credit boilerplate to every change.

## Issue, PR, and commit titles

For issues and PRs **in this repository**, use a descriptive type-only issue title (`docs:`, `bug:`, `ci:`, etc.) and a clear PR title matching the actual change. Include evidence, local validation and measurable acceptance criteria. Other repositories own their issue and PR formats and the checks that enforce them. The prior [cross-repository writing standard](docs/ISSUE_PR_COMMIT_STANDARD.md) is historical, not a requirement.

## How to Contribute

### Reporting Issues

- **Bugs**: Open an issue in the relevant repository with:
  - Clear description of the problem
  - Steps to reproduce
  - Expected vs. actual behavior
  - Environment details (Python/Node.js/Go version, OS, dependency versions)

- **Feature Requests**: Open a discussion or issue describing:
  - The problem you're solving
  - Proposed solution
  - Alternative approaches considered

### Pull Requests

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

1. **Fork** the repository and create a focused branch from its current default branch
2. **Develop** your changes with clear, focused commits
3. **Test** your changes (see repository-specific docs)
4. **Document** your changes with comments and docstrings
5. **Submit** a pull request with:
   - Clear title and description
   - Reference to related issues
   - Explanation of changes and rationale

### Discussions

Use [GitHub Discussions](https://github.com/orgs/cubrid-lab/discussions) for:
- Questions about usage
- Design proposals
- Architecture discussions
- Community ideas

For background on connector styles, the [language-native connector notes](docs/LANGUAGE_NATIVE_CONNECTORS.md) are optional reading, not a cross-repository design requirement. Design and release decisions belong to the owning project.

## Development Setup and code style

Every repository controls its language-specific tools, runtime compatibility,
tests, documentation and release process. Before changing code, consult
the owning repository's `CONTRIBUTING.md`, manifests, build scripts and
GitHub Actions workflows. Their actual commands override examples given here.

The [language-specific repository index](docs/LANGUAGE_DEVELOPMENT_POLICY.md) may help locate project instructions, but it does not override any repository's own toolchain or release procedure.

Do not assume Python always has the same Ruff or Mypy version, every
TypeScript project uses ESLint/Prettier rather than Biome, or every
repository includes a `make lint` or `npm run format` script. Use
the tools, version pins and non-mutating CI checks that the repository
**actually** defines. This common guidance does not mandate a new
formatter, compiler, test framework or CI gate.

The former [change-impact CI policy](docs/CI_CHANGE_IMPACT_POLICY.md) is historical. Each repository chooses and verifies its own risk-appropriate CI selection.

## Commit Convention

For commits to this `.github` repository, use:

```
<type>: <description>

<optional body>
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `chore`: Build, CI, dependency updates, or non-functional changes
- `ci`: CI/CD workflow changes
- `style`: Code style (formatting, linting)
- `test`: Test additions or improvements
- `refactor`: Code refactoring without feature changes

**Examples:**

```
feat: add CUBRID type mapping for CLOB and BLOB

Implements full support for CUBRID collection types (SET, MULTISET, SEQUENCE).
Adds comprehensive test coverage and documentation.

fix: handle NULL values in ON DUPLICATE KEY UPDATE

Resolves issue where NULL values in conflict resolution caused type errors.
```

## Issue intake and ownership

File issues in the repository that owns the change, not in a central development
tracker. New reports start as `status: needs triage`: maintainers confirm the
problem, duplicates, issue type, scope and relative priority against the local
open backlog. Use `priority: critical/high/medium/low`, `size: XS/S/M/L/XL`,
and `difficulty: beginner/intermediate/advanced` when the evidence supports a
specific difficulty; otherwise leave difficulty unset and record uncertainty.
Only after checking the saved labels and review outcome
may they remove the triage status. Issue priority is not PR approval or job
readiness.

Human-led outside contributors can work on unclaimed issues without prior assignment, whether or not they use an AI assistant.
Autonomous agents (including externally operated agents) working in this repository must have explicit issue-specific authorization, an accountable human operator, and a confirmed assignee before implementation. Check current assignments, comments and overlapping PRs first. Newcomer-reserved `good first issue` work is exclusively for human-led contributors, including those who direct AI assistance. Autonomous agents must not claim, comment on, edit, assign, relabel, close, implement, submit PRs for, or otherwise take over or bypass existing newcomer-reserved issues; there are no exceptions, including issue-specific maintainer authorization. Agents may identify and report new newcomer opportunities without taking ownership of them. No autonomous access to release credentials, workflow approval, merge or publication is implied.
Issue templates and automation belong to the individual repository. No local exception permits an autonomous agent to take newcomer-reserved work.

## PR review outcomes

Use the same decision labels for every PR, whether human-authored or AI-assisted:

- **`APPROVE`** a reviewed, non-blocking change; optional suggestions can accompany approval instead of delaying it.
- **`REQUEST_CHANGES`** for an actionable must-fix defect, with the affected code and required correction clearly identified.
- **`COMMENT`** when asking a question or when a review is not yet decisive. The author cannot approve their own PR; never imply an AI review is an independent human approval.
- Code approval and GitHub Actions **run approval** are separate. `action_required`, pending, failed or stale required CI checks do not permit merge, even if a code review is approved. Confirm final-head CI, resolved blocking findings, applicable independent/security/integration requirements and the maintainer's merge decision before merging.

See [AGENTS.md — PR review outcomes](AGENTS.md#pr-review-outcomes-common-decision-rules). Existing repository-specific branch, release, security and required-review safeguards continue to apply.

All participating CUBRID Lab repositories, including this one, follow the organization [PR review standard](docs/PR_REVIEW_STANDARD.md): check automated review results and reply to every review comment before merging, get an independent review for library code, public API, CI/publish workflows and release notes, and never approve your own PR.

## Pull Request Process

The process below applies to contributions **to this repository**, regardless of implementation tool (human-authored or AI-assisted). Other repositories have their own PR processes.
No contributor is required to install or obtain a review from a particular AI tool.

1. **Create a focused PR.** Describe why the change is needed, what it changes,
   its tests, and any affected documentation. Contributors may work on unclaimed
   issues without prior assignment, subject to the repository's coordination rules.
2. **Validate through GitHub CI.** Required GitHub Actions checks are the
   authoritative test result. They must pass on the final relevant head before
   merge, including repository-appropriate lint, format, unit, integration/live,
   security and documentation checks. For forks awaiting Actions approval, a
   maintainer reviews the proposed changes before allowing workflows to run.
   Local tests are helpful and should be reported honestly but are not an
   additional mandatory gate.
3. **Review the changes.** Reviewers assess correctness, tests, risk, security,
   maintainability and scope. AI-assisted code review (Oracle, Copilot,
   `agent-review`, etc.) is optional and advisory only. Bot summaries or green
   CI never imply a maintainer approval. Automated review results that do run
   are still read and every review comment gets a reply, as described in the
   [PR review standard](docs/PR_REVIEW_STANDARD.md).
4. **Address findings.** Correct verified defects, record accepted exceptions or
   follow-ups, and rerun required checks after updates. Do not merge with
   unresolved critical/security defects or failing required checks.
5. **Maintainer merge decision.** The responsible maintainer confirms the final
   head, required checks, review outcome and any project-specific release
   requirements. Security-sensitive, high-impact workflow/permission and
   publishing changes require an independent maintainer's approval when
   applicable. Keep existing branch protections; adjust them only via an
   intentional, separately reviewed repository-specific change.

For CI changes in this repository, verify its own required status checks and safe behavior. CI changes in another repository must be assessed against that repository's actual workflows, supported tests and permissions.

Each repository defines its own review criteria and test commands, in addition
to the organization [PR review standard](docs/PR_REVIEW_STANDARD.md). Do not
assume its required checks, branch rules, merge method or publication controls
match this repository's settings.

For this repository, disclose material autonomous or AI-generated implementation in the PR and describe the scope of verification that actually occurred. Specific tool/model attribution is optional unless needed to reproduce evidence; routine editor assistance need not be declared. Add a coauthor trailer only for a real contributor and only when permitted by the target project. Do not insert named agent credits or boilerplate trailers in every commit, or invent human contributions or approvals.

## License

Contributions follow the **license of the target repository** (for example, the CUBRID engine and individual drivers may use different licenses). Check that repository's `LICENSE` and contribution requirements before submitting; do not assume every CUBRID Lab project uses MIT.

## Code of Conduct

Please review our [Code of Conduct](CODE_OF_CONDUCT.md) before contributing. We are committed to providing a respectful and inclusive community for all participants.

---

**Questions?**
- 💬 Post in [GitHub Discussions](https://github.com/orgs/cubrid-lab/discussions)
- 📧 Contact maintainers via the issue tracker

Thank you for contributing to CUBRID Lab!

## Finding Work (labels)

| Label | Meaning |
|---|---|
| `good first issue` | Small, scoped, acceptance criteria written — maintainers will mentor |
| `help wanted` | Maintainers welcome an external PR and will answer questions |
| `size: XS`–`XL` | Expected change size / effort |
| `difficulty: beginner` / `intermediate` / `advanced` | Required expertise and correctness risk, independent of size |
| `area: ...` | Repo-specific domain (e.g. `area: async`) |
| `bug` / `enhancement` / `documentation` | Work type (auto-applied by issue templates) |

The full org label scheme lives in [`.github/labels.yml`](.github/labels.yml).
See the [difficulty rubric](docs/ISSUE_DIFFICULTY.md) for examples and evidence requirements.


## Issue handoff and development progress

Use the issue and PR's actual state as evidence. Classification, authorization,
implementation, review and completion are **different decisions**:

1. **Intake / triage:** A newly filed issue starts with `status: needs triage`.
   Check evidence or reproduction, duplicate open/closed issues and overlapping
   PRs, repository scope, type, priority, size, difficulty (when evidence supports
   it), dependencies, and verifiable acceptance criteria. A maintainer removes the
   intake label only after
   confirming the saved GitHub metadata. Do not infer priority, size, difficulty,
   or triage completion automatically from the title or an AI suggestion.
2. **Ready:** Triage completion alone does not authorize development. Record
   the Ready decision in the issue only when the intended outcome and non-goals are bounded, blockers
   have been resolved, and any repository-specific product, architecture,
   safety or compatibility decisions have been accepted. Unresolved research
   remains investigation; blocked work records its dependency and next action.
3. **In Progress:** Before maintainer-directed or autonomous implementation,
   identify the actual implementer in the GitHub Assignee field, check whether
   another open PR already owns the change, and link the implementation PR to
   its issue. Human-led outside contributors may propose a change on an
   unclaimed issue without prior assignment or an AI-tool-specific approval;
   coordinate with existing assignees and follow the local contribution rules.
4. **In Review:** A PR is in review only when its scoped change and verification
   evidence are available. Check the required CI on the final PR head, test
   coverage appropriate to the risk, unresolved review findings and any
   repository-specific independent review or live-system validation. A bot
   review or passing CI cannot replace an outstanding product/safety decision.
5. **Done:** Record the actual disposition: a merged and validated change,
   a completed investigation with evidence, or an explained duplicate/not-
   planned closure. Use an issue-closing PR keyword only if merging actually
   satisfies its acceptance criteria. A merged PR is not proof that any
   deferred integration, fault, security or release verification has passed.

**Tracking without boards:** GitHub Issues and pull requests are the only
workflow tracker. The sole lifecycle label is `status: needs triage` for
unreviewed intake. Once triage is completed, remove that label after checking
the actual saved issue metadata; do not create `status: ready`, `status: in
progress`, or other duplicate workflow labels. Record the **Ready** decision,
remaining dependencies, and next action in the issue. For **In Progress**,
identify the actual implementer using Assignees and add a concise start/handoff
comment; link the working PR when it exists. **In Review** is visible from the
linked open, non-draft PR and its actual review/check status. A **Blocked**
issue records the blocker, responsible party, and unblock condition in a
comment. **Done** is the issue's Closed state with the recorded validated
outcome or explained disposition, not merely the existence of a merged PR.
Do not configure or depend on GitHub Projects/boards. Priority measures impact,
size estimates effort, and difficulty describes required expertise and
correctness risk; none represents work-in-progress.
This guidance introduces no new automated merge gate and does not supersede
this repository's design, testing, security, or release requirements.
