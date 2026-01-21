# analyze board
def analyzeboard(board):
    wins = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]
    for w in wins:
        if board[w[0]] != 0 and board[w[0]] == board[w[1]] == board[w[2]]:
            return board[w[0]]
    return 0


# minmax alogorithm 
def minimax(board, player):
    result = analyzeboard(board)
    if result != 0:
        return result * player

    best = -2
    for i in range(9):
        if board[i] == 0:
            board[i] = player
            score = -minimax(board, -player)
            board[i] = 0
            best = max(best, score)
    return best if best != -2 else 0

# computer move

def computer_move(board):
    best = -2
    move = -1

    for i in range(9):
        if board[i] == 0:
            board[i] = 1  # Computer = O
            val = -minimax(board, -1)
            board[i] = 0
            if val > best:
                best = val
                move = i

    board[move] = 1
    return board
