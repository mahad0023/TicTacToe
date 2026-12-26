class Board:
    WIN_LINES = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
        (0, 4, 8), (2, 4, 6),             # diagonals
    ]

    def __init__(self):
        self.cells = [" "] * 9

    def is_valid_move(self, position):
        return 0 <= position <= 8 and self.cells[position] == " "

    def place(self, position, symbol):
        self.cells[position] = symbol

    def available_moves(self):
        return [i for i, c in enumerate(self.cells) if c == " "]

    def winning_line(self):
        """Return the winning line (tuple of 3 indexes) or None."""
        for a, b, c in self.WIN_LINES:
            if self.cells[a] != " " and self.cells[a] == self.cells[b] == self.cells[c]:
                return (a, b, c)
        return None

    def winner(self):
        line = self.winning_line()
        return self.cells[line[0]] if line else None

    def is_full(self):
        return " " not in self.cells
    