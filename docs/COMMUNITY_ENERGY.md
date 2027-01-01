# Community energy banner

The organization profile's original campaign illustration celebrates humans and
coding assistants collaborating on CUBRID tooling. It depicts fictitious
characters representing Codex, Copilot, Claude, Grok, DeepSeek, Gemini and a
wider community (including Qwen, Cursor, OpenCode and Kimi). These are not
official mascots, endorsements, sponsors, partners, or verified tool-use
attribution. Nobody needs to use an AI tool to contribute.

## Data and rendering

The public aggregate starts on 2026-09-01 UTC. GitHub's public issue/PR search
is restricted to merged PRs in public repositories of the organization.
Repository deletion or visibility changes may affect historical counts. The
query partitions date ranges exceeding the 1,000-result search limit and refuses
incomplete, inconsistent or duplicate pages. The distinct stable numeric
GitHub author IDs determine the account count; the maintainer account (ID
8798819 and login yeongseon), deleted-user placeholder and bot authors are
excluded. This is a count of accounts, not unique people, agents, or all
possible contributions. The PR count uses the same included authors.

The daily run at 00:23 UTC (09:23 Korea time) collects through the previous
completed UTC day. A manual run freezes the current UTC timestamp (to the
second) and includes that partial day. Pagination changes abort the run. A
scheduled run with an older cutoff than an already published manual run
retains the newer aggregate without overwriting it. The initial aggregate is a verified partial-day snapshot:
148 accounts, 453 merged PRs, checked 2027-01-01 11:34 UTC, eight complete
public search pages (751 results including 298 bot PRs). No author identifiers
or private data are published. Search indexing delays and API failures may
delay updates; if collection/rendering fails, the last successful image and
aggregate remain. The unauthenticated public search can encounter shared-runner IP rate limits; bounded retries and the retained last successful publication protect against partial counts. Do not replace the workflow with repository-scoped authentication that may undercount other repositories or private credentials.

The radius grows monotonically with the number of unique external accounts
using a bounded square-root curve, so the sphere stays visible in the image.
At zero it disappears. Text and subject names are typeset; native HTML/Markdown
links and message remain readable on narrow displays even when image labels
are small. The image and aggregate live on the dedicated
`community-energy-assets` branch. GitHub's scheduled Actions can be delayed and
image caches may not refresh immediately. The publication workflow never
pushes the default branch and does not make PRs. Run it manually on `main`
to retry. Do not force-push the publication branch.

## Art provenance and use

The background plate and transparent sphere were generated specifically for
this campaign on 2027-01-01, with the organization's own three-color cube
emblem as a reference for the jacket. The artwork uses original characters,
not a Dragon Ball image or character or any third-party logo. The maintainer
requested the scoped emblem-in-jacket use for the CUBRID Lab organization
profile in [issue #154](https://github.com/cubrid-lab/.github/issues/154).
This does not change the official pinned profile emblem or grant general
redistribution rights; the visual assets are not covered by an MIT grant.
Follow the organization's
[brand guidance](https://github.com/cubrid-lab/brand/blob/main/BRAND_USAGE.md)
for other uses. No independent trademark clearance is claimed.

## Offline verification

Requires Python 3 and ImageMagick (7's `magick` or 6's `convert`), with
DejaVu Sans fonts and WebP support.

```sh
python3 -m unittest discover -s scripts -p 'test_community_energy.py'
python3 scripts/community_energy.py --snapshot assets/community-energy/initial.json --output-dir /tmp/community-energy-preview
```

The snapshot option is for reproducible offline rendering only. Production
always obtains a complete public aggregate, then publishes only the generated
`banner.webp` and `latest.json` after a successful render.
