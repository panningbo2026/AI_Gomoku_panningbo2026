from engine.game import GameState, BLACK, WHITE


def test_make_and_undo():
    g = GameState()
    assert g.make_move(7,7)
    assert g.board[7][7] == BLACK
    assert g.undo()
    assert g.board[7][7] == 0


def test_win_detection():
    g = GameState()
    # create five in a row horizontally for BLACK
    for c in range(5):
        g.make_move(7, c)
        # alternate moves to keep turn consistent
        if c < 4:
            g.make_move(0, c)
    assert g.status == "WIN"
