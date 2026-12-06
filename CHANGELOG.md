# Changelog

All notable changes to this project are documented here.

## [1.1.0] - 2026-12-06

### Added

- **Rules-engine import pipeline** (`cetapp/rules_engine.py`, ported from the
  `sjzu-cet-express` skill engine): three-tier PDF text extraction
  (pdftotext `-layout` → PyMuPDF optional → pypdf), structural parsing with
  precise gaps (question number + line number, never guessed), KEYS grid
  sampling verification, passage splitting, and a converter into
  `cet-glass-paper/v1`. Import now prefers this local, zero-AI, seconds-fast
  path; the previous pypdf+AI pipeline remains as automatic fallback when gaps
  are non-empty (behavior preserved).
- **TeleAgent data bridge** (`cetapp/skill_bridge.py`): when AI is not
  configured, submitting an exam writes a pending writing/translation scoring
  task to `ai_bridge/pending/`. The `sjzu-cet-express` skill (TeleAgent) scores
  it against the CET 15-point rubric and writes `ai_bridge/done/`; scores are
  merged back into history on app startup or via the "合并 TeleAgent 评分"
  button on the result page.
- Skill-side paper import interop: the skill can drop parsed
  `cet-glass-paper/v1` papers directly into `data/papers/<id>/paper.json`;
  the paper library picks them up on reload.
- CLI self-check entry: `python -m cetapp.rules_engine --paper <pdf|txt>`.
- Unit tests for the rules engine (structure, gaps, no-listening policy,
  converter round-trip scoring) and the TeleAgent bridge.

### Changed

- Import progress messages now distinguish 本地规则引擎解析 from AI 解析/视觉识别.
- Import metadata records the used engine (`rules` / `legacy`) and any gaps.

## [1.0.0] - 2026-11-01

### Added

- Liquid-glass Flet UI with responsive desktop/mobile navigation.
- Full mock exam flow: writing, listening audio, split-pane reading, translation.
- Absolute deadline countdown, autosave/resume, auto-submit, and history.
- AI selection translation with a persistent wordbook.
- AI writing/translation scoring (CET 15-point scale → 106.5).
- PDF + answer PDF + audio import with local parsing and optional AI vision OCR.
- Fixed `cet-glass-paper/v1` template and import documentation.
- 45 self-authored practice questions, wrongbook, wordbook, history charts.
- Windows DWM titlebar fix for visible caption buttons.
- Support for papers without a listening section.
- Unit tests for scoring, persistence, timer, paper schema, AI fallback, and wordbook.

### Changed

- Reading banks moved to the top of the right question pane.
- Section B hints show a complete first sentence (full paragraph on hover).
- Reading passages are reflowed into paragraphs with first-line indentation.
- Word bank uses readable cards instead of a single small text block.

### Security / distribution

- No API key is included in the repository.
- Official CET PDFs, answer PDFs, and listening audio are intentionally excluded.
- Runtime data, imported papers, build artifacts, and local screenshots are gitignored.

> AI生成
