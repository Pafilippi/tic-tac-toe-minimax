from tictactoe.board import winner, available_moves, is_game_over, new_board

N = None


def test_winner_detects_row():
    board = ["X", "X", "X",
             "O", "O", N,
             N,   N,   N]
    assert winner(board) == "X"

def test_winner_detects_column():
    board = ["O","X",N,
             "O",N,"X",
             "O",N,"X"]
    assert winner(board)=="O"

def test_winner_detects_diagonal():
    board = [ N, "X","O",
             "O","O","X",
             "O", N, "X"]
    assert winner(board)=="O"

def test_no_winner_on_empty_board():
    board = [N,N,N,
             N,N,N,
             N,N,N]
    assert winner(board) is None

def test_no_winner_on_full_draw_board():
    board = ["O","X","X",
             "X","O","O",
             "O","X","X"]
    assert winner(board) is None

def test_available_moves_on_empty_board():
    board=new_board()
    assert [0,1,2,3,4,5,6,7,8] == available_moves(board)

def test_available_moves_excludes_taken_cells():
    board = ["O","X",N,
            "X",N,N,
            N,"X","X"]
    assert [2,4,5,6]==available_moves(board)

def test_game_over_when_someone_wins():
    board =[ N, "X","O",
            "O","O","X",
            "O", N, "X"]
    assert is_game_over(board)

def test_game_over_when_board_full():
    board = ["O","X","X",
             "X","O","O",
             "O","X","X"]
    assert is_game_over(board)

def test_game_not_over_mid_game():
    board = ["O","X","X",
             "X","O", N,
             "O", N, "X"]
    assert not is_game_over(board)

    