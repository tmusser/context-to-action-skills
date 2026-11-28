# Changelog

## [Unreleased]

### Added

- `open-loops` for optional, user-owned cross-session obligation ledgers with stable IDs, evidence-backed transitions, and read-only `brief-me` handoff.

- `LLM.md` as a compact agent-readable guide to the repo.
- README front-door cleanup, including the routing table and compatibility/control matrix.
- A clearer repo-specific `AGENTS.md`.
- A portable output contract inside every installed skill.
- Validation that rejects skill links escaping the installed skill folder.
- Canonical numbered source files paired one-to-one with every expected JSON fixture.
- Fixture validation for source-pair completeness, anchor resolution, and substantive source overlap.
- An optional operator-profile setup flow bundled with `brief-me` for tailoring priority, compression, ordering, terminology, and response behavior without weakening grounding or mutation guardrails.

### Changed

- README sections were consolidated for faster scanning.
- The quickstart now asks users to choose one install target instead of running both installers.
- Downstream skills now accept fact ledgers or conversation-state records explicitly and preserve their source classifications.
- Optional template references no longer use repository-relative paths that break after installation.
- Fixture anchors now use a stable `Line N` or `Lines N-M` format.

### Fixed

- Installed skills no longer depend on `../../references` or `../../templates` paths that are absent from the installed layout.
- Assumptions, open questions, proposed actions, and stakeholder positions may not be promoted into facts, decisions, commitments, owners, or deadlines without new source support.
- Expected fixture records can no longer pass validation with missing, generic, or out-of-range source anchors.
