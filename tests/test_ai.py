from tictactoe.ai import best_move
from tictactoe.board import winner, available_moves, other_player,is_game_over,new_board

N = None

def test_IA_Win():
    board=["O","O",N,
           "X","X",N,
            N,  N,  N]
    assert best_move(board,"O") == 2

def test_IA_block():
    board=["X","X", N,
            N, "O", N,
            N,  N,  N]
    assert best_move(board, "O") == 2

def test_IA_win_block():
    board = ["X","X", N,
             "O","O", N,
              N,  N, "X"]
    assert best_move(board, "O") == 5, "prefer to win at index 5"

def test_IA_last():
    board = ["X","X","O",
             "O","O","X",
             "X", N, "X"]
    assert best_move(board, "O") == 7

def test_IA_First():
    board = ["X",N, N,
              N, N, N,
              N, N, N]
    assert best_move(board, "O") in range(1,8)

def test_IA_BlockX():
    board=["X", N , N,
           "O","O", N,
            N,  N,  N]
    assert best_move(board, "X") == 5

def test_IA_WinX():
    board=["O", N ,N,
           "X","X",N,
            N,  N, N]
    assert best_move(board,"X") == 5

#----------------------Test all games----------------------#

def play_all_games(board, player_to_move, ai_player):
    if is_game_over(board):
        assert winner(board)!= other_player(ai_player)
        return

    if player_to_move==ai_player:
        move=best_move(board,ai_player)
        board[move]=ai_player
        play_all_games(board,other_player(player_to_move),ai_player)
        board[move]=None

    else:
        for move in available_moves(board):
            board[move]=player_to_move
            play_all_games(board,other_player(player_to_move),ai_player)
            board[move]=None

def test_Human_First():
    board=new_board()
    play_all_games(board,"X","O")


def test_AI_First():
    board=new_board()
    play_all_games(board,"O","O")


