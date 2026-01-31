from typing import List, Tuple, Optional

EMPTY = 0
BLACK = 1
WHITE = 2

class Move:
    def __init__(self, row: int, col: int, player: int, timestamp: float = 0.0):
        self.row = row
        self.col = col
        self.player = player
        self.timestamp = timestamp

class GameState:
    def __init__(self, size: int = 15):
        self.size = size
        self.board = [[EMPTY for _ in range(size)] for _ in range(size)]
        self.current_player = BLACK
        self.move_history: List[Move] = []
        self.status = "IN_PROGRESS"  # IN_PROGRESS, DRAW, WIN
        self.winner: Optional[int] = None

    def in_bounds(self, row: int, col: int) -> bool:
        return 0 <= row < self.size and 0 <= col < self.size

    def legal_moves(self) -> List[Tuple[int,int]]:
        moves = []
        for r in range(self.size):
            for c in range(self.size):
                if self.board[r][c] == EMPTY:
                    moves.append((r,c))
        return moves

    def make_move(self, row: int, col: int) -> bool:
        if not self.in_bounds(row,col):
            return False
        if self.board[row][col] != EMPTY:
            return False
        if self.status != "IN_PROGRESS":
            return False

        p = self.current_player
        self.board[row][col] = p
        self.move_history.append(Move(row, col, p))

        if self._check_win_from(row, col, p):
            self.status = "WIN"
            self.winner = p
        elif not self.legal_moves():
            self.status = "DRAW"
        else:
            self.current_player = BLACK if p == WHITE else WHITE
        return True

    def undo(self) -> bool:
        if not self.move_history:
            return False
        last = self.move_history.pop()
        self.board[last.row][last.col] = EMPTY
        self.current_player = last.player
        self.status = "IN_PROGRESS"
        self.winner = None
        return True

    def _check_win_from(self, row: int, col: int, player: int) -> bool:
        # Check 4 directions for five in a row
        directions = [(1,0),(0,1),(1,1),(1,-1)]
        for dr,dc in directions:
            count = 1
            # forward
            r,c = row+dr, col+dc
            while self.in_bounds(r,c) and self.board[r][c] == player:
                count += 1
                r += dr; c += dc
            # backward
            r,c = row-dr, col-dc
            while self.in_bounds(r,c) and self.board[r][c] == player:
                count += 1
                r -= dr; c -= dc
            if count >= 5:
                return True
        return False


if __name__ == "__main__":
    # quick smoke
    g = GameState()
    assert g.make_move(7,7)
    assert g.board[7][7] == BLACK
