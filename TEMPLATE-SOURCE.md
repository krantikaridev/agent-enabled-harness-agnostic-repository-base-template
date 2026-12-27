# Template source

Source repo: krantikaridev/agent-skills
Source path: skills/agent-ready-repo/templates
Source commit: 22e9899bc0b34f8f9731b6573d688c6a247a82ad

The source commit above is on the unmerged agent-skills pull request #5 (branch `cursor/sister-playbook-skills-b1f5`), not on its main branch.
The tree here does not match that commit: files such as `AGENTS.md`, `README.md`, `docs/README.md` and `docs/SKILL-MAP.md` were edited in this repository.
Treat this repository, not the source, as the current template until the two are reconciled.
This file lists everything the template is built from. Update it in the same pull request as any change below.

## Shared skills and roles (krantikaridev/agent-skills)

Skills stay in agent-skills and are referenced, not copied. Paths are in `docs/AGENT_HARNESS.md`; use and reason are in `docs/SKILL-MAP.md`.

| Piece | Where in agent-skills | How used here |
|---|---|---|
| agent-ready-repo | `skills/agent-ready-repo` | Source of this template and of the bootstrap scripts |
| epic | `skills/epic` | Referenced |
| parallel-agent-brief | `skills/parallel-agent-brief` | Referenced |
| provisional-decision | `skills/provisional-decision` | Referenced |
| two-reader-writing | `skills/two-reader-writing` | Referenced |
| ux-review | `skills/ux-review` | Referenced |
| Role agents (5) | `agents/` | Copied to `.claude/agents/`; model tiers renamed to Claude model names |

The five role agents are story-worker, feature-builder, domain-advisor, heldout-author and research-scout.

## Third-party sources

| Source | Version | Licence | How used |
|---|---|---|---|
| [broadvale-public/prodstead-spec](https://github.com/broadvale-public/prodstead-spec) | 0.2.0, commit `e833f49bb3f57a4f79b7a4e099f40620d2dff931` | MIT | Six skills vendored unmodified in `.prodstead-spec/`; CI runs `npx prodstead-spec@0.2.0 check .`. Details: `.prodstead-spec/README.md` |
| [kunchenguid/vision](https://github.com/kunchenguid/vision) | Not pinned | MIT | Referenced from `VISION.md` for drafting the vision. Not vendored |
| [koalaman/shellcheck](https://github.com/koalaman/shellcheck) | v0.12.0, binary checksum pinned | GPL-3.0 | Downloaded in CI to lint `scripts/` |
| actions/checkout | v4.2.2, pinned by commit | MIT | CI |
| actions/setup-node | v4.4.0, pinned by commit | MIT | CI, to run prodstead-spec |

## Changed here after generation

These came in as pull requests on this repository, not from the agent-skills source:
- `docs/AGENT-OPERATIONS.md` (#5)
- `.prodstead-spec/` (#6)
- `spec/` starter and the prodstead-spec CI check (#7)
- `docs/DRIVE.md` (#8)

Do not run the materialize script over this repository until the source is reconciled. It would overwrite these and other edits.
