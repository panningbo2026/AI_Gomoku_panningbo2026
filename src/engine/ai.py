import random
from typing import Optional, Tuple
from engine.game import GameState, BLACK, WHITE


def choose_move_easy(state: GameState) -> Optional[Tuple[int,int]]:
    moves = state.legal_moves()
    if not moves:
        return None
    return random.choice(moves)


def choose_move_hard(state: GameState, ai_player: int) -> Optional[Tuple[int,int]]:
    # Try to win in one move
    for r,c in state.legal_moves():
        state.board[r][c] = ai_player
        win = state._check_win_from(r,c,ai_player)
        state.board[r][c] = 0
        if win:
            return (r,c)

    # Block opponent's immediate win
    opponent = BLACK if ai_player == WHITE else WHITE
    for r,c in state.legal_moves():
        state.board[r][c] = opponent
        opp_win = state._check_win_from(r,c,opponent)
        state.board[r][c] = 0
        if opp_win:
            return (r,c)

    # Fallback: choose center-proximate move
    center = state.size // 2
    candidates = sorted(state.legal_moves(), key=lambda m: abs(m[0]-center)+abs(m[1]-center))
    return candidates[0] if candidates else None


if __name__ == "__main__":
    s = GameState()
    mv = choose_move_easy(s)
    assert mv is not None
