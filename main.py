class Board:
    def __init__(self, rows=3, cols=3):
        self.board = [[' ' for _ in range(cols)] for _ in range(rows)]

    def display(self):
        for i, row in enumerate(self.board):
            print('|'.join(row))
            if i<len(self.board)-1:
                print('-' * (len(row) * 2))
    
    def is_full(self):
        return all(cell != ' ' for row in self.board for cell in row)
    
    def  reset(self):
        for r in range(len(self.board)):
            for c in range(len(self.board[0])):
                self.board[r][c] = ' '

class Game:
    def __init__(self, player1, player2):
        self.board = Board()
        self.player1 = player1
        self.player2 = player2
        self.current_player = player1

    def switch_player(self):
        self.current_player = self.player1 if self.current_player == self.player2 else self.player2

    def make_move(self, row, col):
        if self.board.board[row][col] == ' ':
            self.board.board[row][col] = self.current_player.symbol
            return True
        return False

    def check_winner(self, symbol):
        b = self.board.board
        # Check rows and columns
        if all(b[r][c] == symbol for r, c in enumerate(range(3))) or all(b[c][r] == symbol for r, c in enumerate(range(3))):
            return symbol
        elif all(b[i][i] == symbol for i in range(3)) or all(b[i][2-i] == symbol for i in range(3)):
            return symbol
        return None
    
    def game(self):
        while True:
            self.board.display()
            row, col = map(int, input(f"{self.current_player.name}'s turn ({self.current_player.symbol}). Enter row and column (0-2): ").split())
            if self.make_move(row, col):
                if self.check_winner(self.current_player.symbol):
                    self.board.display()
                    print(f"{self.current_player.name} wins!")
                    break
                elif self.board.is_full():
                    self.board.display()
                    print("It's a draw!")
                    break
                self.switch_player()
            else:
                print("Invalid move. Try again.")

    
class Player:
    def __init__(self, name, symbol):
        self.name = name
        self.symbol = symbol

if __name__ == "__main__":
    p1 = Player("Player 1", "X")
    p2 = Player("Player 2", "O")
    game = Game(p1, p2)
    game.game()