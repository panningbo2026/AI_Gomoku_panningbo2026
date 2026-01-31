---
description: "Task list for Gomoku Windows Desktop feature"
---

# Tasks: Gomoku Windows Desktop

**Input**: Design documents in `specs/001-gomoku-windows-app/` (spec.md, plan.md, research.md, data-model.md, contracts/, quickstart.md)

## Phase 1: Setup (Shared Infrastructure)

- [ ] T001 Create project skeleton directories and files: create `src/`, `src/engine/`, `src/tests/`, `dist/`, `scripts/`, `docs/`, and `specs/001-gomoku-windows-app/quickstart.md`
- [ ] T002 Initialize Python virtual environment and add activation instructions to `README.md` (create `README.md` at repository root)
- [ ] T003 [P] Add `requirements.txt` with development deps in `requirements.txt`
- [ ] T004 [P] Add quickstart and build instructions in `specs/001-gomoku-windows-app/quickstart.md`

---

## Phase 2: Foundational (Blocking Prerequisites)

- [ ] T005 [P] Implement core `GameState` and `Move` models in `src/engine/game.py` (board, move history, win/draw detection, undo)
- [ ] T006 [P] Implement AI strategies in `src/engine/ai.py` (Easy: random/heuristic, Hard: win/block heuristic)
- [ ] T007 [P] Add unit tests for game logic in `src/tests/test_game.py` (make/undo/win detection)
- [ ] T008 [P] Implement application entrypoint and basic tkinter UI in `src/main.py` (canvas board, click handling, menu)
- [ ] T009 [P] Add packaging script and PyInstaller config: `scripts/build_windows.sh` and optional `pyinstaller.spec`

**Checkpoint**: After these tasks, core game logic, AI, UI entrypoint, and packaging pipeline exist and can be used to run an MVP locally.

---

## Phase 3: User Story 1 - Start and play a game vs computer (Priority: P1) 🎯 MVP

**Goal**: Allow a user to launch the app and play a complete Human vs Computer game (15x15 board), with win/draw detection and in-app game-over messages.

**Independent Test**: Launch `python src/main.py`, select Play vs Computer (default), place a move, observe AI move, and play until win/draw.

- [ ] T010 [US1] Implement full play loop wiring in `src/main.py` (human move → update board → AI move → update board)
- [ ] T011 [US1] Implement AI difficulty selection UI in `src/main.py` and persist current selection in `src/engine/game.py` or `src/main.py`
- [ ] T012 [US1] Ensure win and draw detection updates UI: highlight winning line (if implemented) and show `messagebox` in `src/main.py` when game ends
- [ ] T013 [US1] Create an integration smoke test script `scripts/smoke_run.sh` that launches `python src/main.py` and verifies the process starts (logs to `logs/smoke_run.log`)
- [ ] T014 [US1] Document the independent test procedure in `specs/001-gomoku-windows-app/quickstart.md` (steps to run and verify MVP)

**Checkpoint**: Completing these tasks produces a runnable MVP meeting the core success criteria.

---

## Phase 4: User Story 2 - Adjust difficulty and restart (Priority: P2)

**Goal**: Allow the user to change AI difficulty (Easy/Hard) and restart a new game without restarting the app.

**Independent Test**: Start a game, change difficulty via menu, start new game, verify AI behavior changes and new game starts with empty board.

- [ ] T015 [P] [US2] Implement "New Game" functionality in `src/main.py` to reset `src/engine/game.py` state and redraw UI
- [ ] T016 [P] [US2] Implement "Undo" action in both `src/engine/game.py` (logic) and `src/main.py` (UI/menu binding)
- [ ] T017 [US2] Add unit tests for difficulty and undo behavior in `src/tests/test_undo_difficulty.py`
- [ ] T018 [US2] Add UI labels/tooltips for difficulty and new game in `src/main.py` (improve discoverability)

---

## Phase 5: User Story 3 - Understand and control the game (Priority: P3)

**Goal**: Make controls discoverable and handle invalid/edge interactions (invalid clicks, rapid clicks); provide minimal in-app help.

**Independent Test**: Verify invalid clicks are ignored (no state change), undo works reliably, and new players find the Play flow within 60 seconds using instructions.

- [ ] T019 [P] [US3] Add input validation and gentle user feedback in `src/main.py` (ignore clicks outside board or on occupied cells; show brief hint)
- [ ] T020 [P] [US3] Implement debounce or simple lock during AI calculation in `src/main.py` to prevent race conditions from rapid clicks
- [ ] T021 [US3] Add a Help/About menu entry in `src/main.py` linking to `README.md` and `specs/001-gomoku-windows-app/quickstart.md`
- [ ] T022 [US3] Add usability note to `specs/001-gomoku-windows-app/quickstart.md` describing controls and expected behavior

---

## Phase N: Polish & Cross-Cutting Concerns

- [ ] T023 [P] Add developer-oriented unit and integration tests in `src/tests/` and configure `pytest` in `pyproject.toml` or CI config
- [ ] T024 [P] Add packaging validation: run `scripts/build_windows.sh` and record build artifacts under `dist/Gomoku64/` and `dist/README.txt`
- [ ] T025 [P] Create a `THIRD_PARTY.md` listing any third-party sources and licenses at `THIRD_PARTY.md`
- [ ] T026 [P] Add a manual Windows test checklist in `docs/windows-test-checklist.md` and capture a short test report `docs/test-report.md`
- [ ] T027 [P] Finalize `specs/001-gomoku-windows-app/tasks.md` and mark feature ready for review

---

## Dependencies & Execution Order

- **Phase 1** (Setup) must be completed before Phase 2 starts.
- **Phase 2** (Foundational) must be completed before User Story phases begin.
- User Story phases (Phase 3+) can run in parallel after Foundational completion; within a story follow test → model → service → UI order.

## Parallel execution examples

- Parallelizable tasks are marked with `[P]`. Example parallel batch after Foundational:
  - `T010 [US1]` implementation (UI wiring)
  - `T015 [US2]` "New Game" implementation
  - `T019 [US3]` input validation and feedback

## Implementation strategy

- MVP: Focus on Phase 1 + Phase 2 + Phase 3 (User Story 1) to produce a runnable executable quickly.
- Next: Add User Story 2 and 3 in a second iteration, then polish and packaging validation.

---

File: `specs/001-gomoku-windows-app/tasks.md`
