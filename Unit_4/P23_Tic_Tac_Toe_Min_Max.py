winning_lines = [
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
]


def winner(board):
    for first, second, third in winning_lines:
        if board[first] != " " and board[first] == board[second] == board[third]:
            return board[first]
    return None


def available_moves(board):
    return [index for index, value in enumerate(board) if value == " "]


def minimax(board, maximizing):
    result = winner(board)
    if result == "X":
        return 1
    if result == "O":
        return -1
    if not available_moves(board):
        return 0

    player = "X" if maximizing else "O"
    scores = []
    for move in available_moves(board):
        next_board = board[:]
        next_board[move] = player
        scores.append(minimax(next_board, not maximizing))
    return max(scores) if maximizing else min(scores)


def best_move(board):
    move_scores = {}
    for move in available_moves(board):
        next_board = board[:]
        next_board[move] = "X"
        move_scores[move] = minimax(next_board, False)
    return max(move_scores, key=move_scores.get)


def display_board(board):
    for row in range(0, 9, 3):
        print(" | ".join(board[row:row + 3]))


def main():
    board = ["X", "O", "X", "O", "X", " ", " ", " ", " "]
    display_board(board)
    print("Best move for X:", best_move(board) + 1)


if __name__ == "__main__":
    main()
