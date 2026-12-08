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

## Purpose
This repository owns CUBRID Lab's GitHub community-health defaults, organization profile, and their local maintenance. Its `AGENTS.md` is **not inherited by other repositories**. An individual repository's own contributor, engineering, CI, release and security instructions are authoritative for that repository.

## Read First
- `README.md`
- `CONTRIBUTING.md`
- `SECURITY.md`
- `SUPPORT.md`
- `docs/agent-playbook.md`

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
  `size: XS/S/M/L/XL`; priority measures urgency, size estimates effort.
  Read back saved GitHub labels before clearing the triage status. Do not
  automate severity guesses or clear triage based on labels alone.
- **Ownership:** outside human contributors can report or improve unclaimed
  work without preapproval or mandatory self-assignment. Maintainer-operated
  autonomous agents need explicit authorization and a verified GitHub assignee
  before implementing internally assigned work; coordinate with the owner
  of any overlapping PR.
- **Implementation:** use the smallest change meeting checked acceptance
  criteria. Do not introduce speculative abstractions, mandatory AI review
  stages, extra CI gates or generic infrastructure for a documentation fix.
- **Completion:** report real checks run, skipped checks and residual risk.
  Required final-head CI and maintainer review decide merge readiness; after
  merge, reconcile only genuinely superseded issues and PRs.

## Validation
- Manually review Markdown rendering and link targets.
- If examples or command snippets change, verify they match this repository's active checks and do not claim authority over other repositories.

## Historical project context — Performance Loop System

The following dated plan and team agreements record an earlier initiative.
They are **not organization-wide contribution prerequisites, active issue
triage gates or restrictions on independent repository work**. Preserve the
history, but use current repository-specific issues and requirements for work.


### What This Is

A continuous **Performance Loop** across the CUBRID ecosystem:
benchmark → profile → optimize driver/ORM → re-benchmark → CI-verified regression prevention.

### Core Repos

Current release versions: live badges in [`profile/README.md`](profile/README.md).

| Repo | Role | Current State |
|------|------|---------------|
| `cubrid-benchmark` | Benchmark suite (Python/TS/Go × CUBRID/MySQL) | Tier 0+1+Extended, CI, GitHub Pages — **most mature** |
| `pycubrid` | Python driver (PEP 249) | stable 1.x on PyPI — **async TLS + STARTTLS hardening, transport contract lock, 1.x compat-check CI gate; 2 perf cycles complete, 19% fetch improvement** |
| `sqlalchemy-cubrid` | SQLAlchemy 2.0–2.1 dialect | stable 1.x on PyPI — **SQLAlchemy 2.0–2.1 compat shims, async integration stability; query compilation optimized** |
| `cubrid-mcp-server` | MCP server (LLM ↔ CUBRID) | 0.x beta on PyPI — **11 read-only tools plus opt-in `execute_write`, read-only whitelist + opt-in write mode, multi-connection, audit log, docs site live** |
| `cubrid-cookbook` | Runnable examples across all languages | Python: **68 examples, 45 CI golden-verified on CUBRID 11.2 + 11.4**, one-command dashboard template; other languages planned |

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
3. Assign one `priority: critical/high/medium/low` and one existing
   `size: XS/S/M/L/XL`, preserving unrelated labels and assignees. Split
   overlarge implementation tasks when independently verifiable.
4. Re-fetch actual issue labels, confirm validity, type, priority and size,
   then remove `status: needs triage` manually. Never let a workflow choose
   priority, close duplicates or clear triage based only on label presence.

These issue-management rules do not change the organization label catalog
or authorize cross-repository master trackers. Every other repository owns
its issue decisions and can adopt the same workflow independently.

## Organization label catalog (explicitly synchronized, not inherited)

Source of truth: [`.github/labels.yml`](.github/labels.yml) — sync with
`python scripts/sync_labels.py`, drift reported weekly by `label-audit`.
Naming: lowercase, spaced-colon prefixes (`priority: high`, `size: S`,
`area: packaging`). Escape-hatch labels (`docs-not-needed`,
`translations-deferred`) share one color. `good first issue` and
`help wanted` are maintainer promises (scoping + mentoring), never
auto-applied. Domain labels are repo-optional `area: ...` only.

### Supporting Repos

`cubrid-client` (TS), `cubrid-go`, `cubrid-rs`, `drizzle-cubrid`, `gorm-cubrid`, `sea-orm-cubrid`

### Execution Phases

| Phase | Period | Focus |
|-------|--------|-------|
| R0: Baseline Reset | Week 1-2 | Scope reset, baseline recording, plan rewrite |
| R1: Measurement | Week 3-5 | Tier 2 ORM benchmarks, reproducibility policy |
| R2: Python Optimization | Week 6-10 | pycubrid profiling, serialization + cursor fetch optimization |
| R3: ORM Validation | Week 11-14 | sqlalchemy-cubrid optimization, 2nd pycubrid cycle |
| R4: Stability | Week 15-18 | cubrid-client resilience (nice-to-have) |
| R5: CI & Regression | Week 19-22 | Compare script, cookbook standardization |
| R6: Finalization | Week 23-32 | Evidence pack, demo, documentation |

### Hero Metric

**Python driver MySQL 대비 성능 갭 감소** — before/after 수치가 핵심 스토리.

### Decision Gate (Week 8)

pycubrid 최적화 결과 +10% 이상이면 계속, 미만이면 Go/TS 성과 중심으로 내러티브 피벗.

### Narrative

"Build Once, Improve Continuously" — 매일 밤 자동 벤치마크, PR마다 회귀 감지, 재현 가능한 one-command 데모.

### Must-Have Deliverables

1. pycubrid before/after 성능 수치
2. Tier 2 ORM 벤치마크
3. Performance Loop 2회 이상 완주 증명
4. one-command 재현 데모 (`docker compose up && make demo`)
5. 증거팩 (차트, 보고서)

## Historical team coordination (2-Person Team)

The notes below describe a past, internally coordinated team process. They do
not require outside contributors to obtain an assignee, prohibit legitimate
collaboration, impose a fixed branch prefix, or block unrelated upstream and
downstream contributions. Active ownership is established by the target
repository's actual GitHub issue, PRs and maintainer guidance.

### Rules

1. **Issue assignment is mandatory before starting work.** GitHub issue에 본인을 assign한 뒤 작업 시작. assign 안 된 이슈는 누구도 작업 중이 아님.
2. **한 이슈에 한 사람.** 같은 이슈에 두 사람이 동시에 작업하지 않는다.
3. **같은 파일 수정 금지.** 서로 다른 이슈더라도 같은 파일을 동시에 수정하면 충돌. 의심되면 먼저 PR 올린 사람이 우선.
4. **Branch naming**: `{username}/{issue-number}-short-description` (예: `jay/19-profiling`)
5. **PR 검토 및 병합.** 필수 GitHub CI 결과와 변경 영향을 확인한 후 책임 Maintainer가 병합을 결정한다. 보안·배포 등 고위험 변경은 독립적인 Maintainer 검토를 거친다.
6. **Phase 순서 존중.** Backlog에 있는 이슈는 해당 Phase의 선행 이슈가 Done이 될 때까지 착수하지 않는다.

### Parallel Work Guidelines

동시 작업 가능한 조합 (충돌 없음):
- Person A: `cubrid-benchmark` repo / Person B: `pycubrid` repo
- Person A: R1 measurement 이슈 / Person B: R2 profiling 준비 (단, R2 본격 최적화는 R1 완료 후)
- Person A: 벤치마크 인프라 (#6, #9) / Person B: profiling 인프라 (#14, #15)

동시 작업 **금지** 조합:
- 같은 repo의 같은 모듈 (예: 두 사람이 동시에 pycubrid/protocol.py 수정)
- upstream/downstream 동시 수정 (예: pycubrid API 변경 + sqlalchemy-cubrid에서 해당 API 사용)

### Daily Sync

- 작업 시작 전 담당 저장소의 Issues 및 Milestones 확인
- 작업 완료 시 PR 생성 및 해당 Issue 상태 업데이트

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
