"""Pure game logic: no Pygame here, so it can be tested and used by the AI."""

# The board is a list of 9 cells, indexed like this:
#   0 | 1 | 2
#   3 | 4 | 5
#   6 | 7 | 8
# Each cell is "X", "O" or None (empty).

WIN_LINES = [
    (0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)
]


def new_board():
    return [None] * 9


def winner(board):
    """Return "X" or "O" if that player has 3 in a line, otherwise None."""
    for a,b,c in WIN_LINES:
        if board[a] is not None and board[a]==board[b]==board[c]:
            return board[b]
    return None


def available_moves(board):
    """Return the list of indices of the empty cells."""
    available = []
    for i in range(len(board)):
        if board[i] is None:
            available.append(i)
    return available

def is_game_over(board):
    """True if someone has won or the board is full."""
    if winner(board)is not None or available_moves(board)==[]:
        return True
    return False



def other_player(player):
    return "O" if player == "X" else "X"
