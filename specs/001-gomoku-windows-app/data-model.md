# data-model.md

## Entities

- **GameState**
  - Fields: `board` (2D array 15x15, values: EMPTY/BLACK/WHITE), `current_player` (BLACK/WHITE), `move_history` (array of `Move`), `status` (IN_PROGRESS, DRAW, WIN), `winner` (nullable).
  - Validation: `board` shape must be 15x15; `move_history` must reflect applied board state; moves cannot be placed on occupied cells.

- **Move**
  - Fields: `row` (int 0-14), `col` (int 0-14), `player` (BLACK/WHITE), `timestamp` (ISO8601).
  - Validation: `row` and `col` in range; move applied to empty cell.

- **Player**
  - Fields: `type` (HUMAN or COMPUTER), `display_name` (string), `ai_difficulty` (if COMPUTER: Easy|Hard).

- **AISettings**
  - Fields: `difficulty` (Easy|Hard), `time_budget_ms` (int, optional).

## State Transitions

- New game: initialize `GameState` with empty board, `current_player` default HUMAN (or user choice).
- Make move: validate move → update board → push to `move_history` → check win/draw → toggle `current_player` or set `status` to WIN/DRAW.
- Undo: pop last move from `move_history`, revert board cell, set `current_player` appropriately.
