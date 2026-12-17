"""Unbeatable tic-tac-toe AI using the minimax algorithm."""

from tictactoe.board import winner, available_moves, other_player


def minimax(board, player_to_move, ai_player, depth):
    w= winner(board)
    if w==ai_player:
        return 10-depth
    if w is not None:
        return depth - 10
    if available_moves(board)==[]:return 0


    scores=[]
    for move in available_moves(board):
        board[move]= player_to_move
        score = minimax(board,other_player(player_to_move),ai_player,depth+1)
        scores.append(score)
        board[move] = None


    if player_to_move == ai_player:
        return max(scores)
    return min(scores)



def best_move(board, ai_player):
    best,bestM=-100,None
    for move in available_moves(board):
        board[move]= ai_player
        score = minimax(board,other_player(ai_player),ai_player,1)
        board[move] = None
        if best < score:
            best,bestM = score,move
    return bestM

