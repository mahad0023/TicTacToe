import random


def random_move(board):
    """Easy mode: pick any free cell."""
    return random.choice(board.available_moves())


def _minimax(board, is_ai_turn, ai, human, depth):
    winner = board.winner()
    if winner == ai:
        return 10 - depth      # faster wins score higher
    if winner == human:
        return depth - 10      # slower losses score higher
    if board.is_full():
        return 0

    symbol = ai if is_ai_turn else human
    scores = []
    for move in board.available_moves():
        board.place(move, symbol)
        scores.append(_minimax(board, not is_ai_turn, ai, human, depth + 1))
        board.cells[move] = " "   # undo the move
    return max(scores) if is_ai_turn else min(scores)


def best_move(board, ai, human):
    """Hard mode: unbeatable minimax move."""
    # Shortcut so the very first move is instant
    if len(board.available_moves()) == 9:
        return random.choice([0, 2, 4, 6, 8])

    best_score = float("-inf")
    best = None
    for move in board.available_moves():
        board.place(move, ai)
        score = _minimax(board, False, ai, human, 1)
        board.cells[move] = " "
        if score > best_score:
            best_score, best = score, move
    return best
