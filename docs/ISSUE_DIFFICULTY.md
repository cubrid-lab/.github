# Issue difficulty and change size

The organization label catalog defines three independent difficulty labels. They help contributors select work by technical prerequisites, not by an estimate of how many lines will change. Every repository owns its triage decisions; the common catalog synchronizes names, colors and descriptions, not ownership or implementation authorization.

| Dimension | Labels | Question answered |
| --- | --- | --- |
| Size | `size: XS/S/M/L/XL` | How much implementation and validation effort is expected? |
| Difficulty | `difficulty: beginner/intermediate/advanced` | What knowledge, reasoning and correctness checks does the work require? |
| Priority | `priority: critical/high/medium/low` | How urgent is the work relative to the local backlog? |

## Difficulty rubric

- **Beginner**: basic repository skills, bounded work with a straightforward path and clear verification; no specialist database semantics required. Example: a localized example correction or a documented command fix.
- **Intermediate**: requires understanding project-specific code, a supported API or data model, and focused tests for normal and failure cases. Example: implementing a small CRUD consumer or validating an input format with several integration boundaries.
- **Advanced**: requires specialist protocol, concurrency, transaction, data-integrity, compatibility, security, or architecture knowledge; subtle failure modes or cross-layer validation are essential. Example: a small CAS decoding fix may be XS/S and advanced; a large mechanical documentation migration may be L and beginner/intermediate.

## Applying the labels

1. Read the issue's evidence, actual affected code, acceptance criteria, dependencies and overlapping PRs. Check the current default-branch source rather than inferring difficulty from title, size, or keyword hits. Distinguish source inspection, offline reproduction and live verification.
2. Select one difficulty independently of size. If scope/evidence is insufficient, leave difficulty unset until reviewed. Do not change priority, existing ownership or triage status solely because difficulty was added.
3. Use `good first issue` and `help wanted` as separate maintainer promises. Newcomer-reserved work remains human-led; autonomous agents must not relabel existing `good first issue` issues even during classification migration. A maintainer may label these personally. Neither difficulty nor size authorizes implementation, workflow execution, merging, deployment or release.
4. Verify the saved labels and report uncertainty. Only the repository's normal maintainer triage process clears `status: needs triage`. Closed historical work is not reopened or relabeled merely to fill a backlog count.

For contribution inventory, count available issues by actual difficulty, excluding assigned or actively claimed work, blockers, overlapping PRs and newcomer reservations. Do not substitute size when difficulty is missing. The catalog and sync script standardize labels across issue-enabled repositories, while each repository decides the difficulty of its own work. No new required CI or automated difficulty assignment is introduced.
