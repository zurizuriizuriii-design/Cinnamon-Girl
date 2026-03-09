# Tic tac toe
class Board: 
    def __init__(self): 
        self.cells = [" " for _ in range(9)] 
 
    def display(self): 
        print("\n") 
        print(f"{self.cells[0]}\t{self.cells[1]}\t{self.cells[2]}") 
        print("-------------------") 
        print(f"{self.cells[3]}\t{self.cells[4]}\t{self.cells[5]}") 
        print("-------------------") 
        print(f"{self.cells[6]}\t{self.cells[7]}\t{self.cells[8]}") 
        print("-------------------") 
        print("\n") 
 
    def update_cell(self, position, symbol): 
        if self.cells[position] == " ": 
            self.cells[position] = symbol 
            return True 
        return False 
 
    def is_full(self): 
        return " " not in self.cells 
 
    def check_winner(self, symbol): 
        win_positions = [ 
            [0,1,2],[3,4,5],[6,7,8],
            [0,3,6],[1,4,7],[2,5,8],
            [0,4,8],[2,4,6]         
        ] 
        for pos in win_positions: 
            if all(self.cells[i] == symbol for i in pos): 
                return True 
        return False 
 
 
class Player: 
    def __init__(self, name, symbol): 
        self.name = name 
        self.symbol = symbol 
 
 
class Game: 
    def __init__(self): 
        self.board = Board() 
        self.player1 = Player("Player 1", "X") 
        self.player2 = Player("Player 2", "O") 
        self.current_player = self.player1 
 
    def switch_player(self): 
        if self.current_player == self.player1: 
            self.current_player = self.player2 
        else: 
            self.current_player = self.player1 
 
    def play(self): 
        print("Welcome to Tic-Tac-Toe Game (OOP Version)") 
        print("Positions are from 1 to 9 as shown below") 
        print("1\t2\t3") 
        print("-----------------") 
        print("4\t5\t6") 
        print("-----------------") 
        print("7\t8\t9") 
        print("-----------------") 
 
        while True: 
            self.board.display() 
            print(f"{self.current_player.name}'s turn ({self.current_player.symbol})") 
 
            try: 
                pos = int(input("Enter position (1-9): ")) - 1 
            except ValueError: 
                print("Invalid input! Enter a number between 1 and 9.") 
                continue 
 
            if pos < 0 or pos > 8: 
                print("Position must be between 1 & 9") 
                continue 
 
            if not self.board.update_cell(pos, self.current_player.symbol): 
                print("Cell already occupied! Try another position") 
                continue 
 
            if self.board.check_winner(self.current_player.symbol): 
                self.board.display() 
                print(f"{self.current_player.name} wins the game!") 
                break 
 
            if self.board.is_full(): 
                self.board.display() 
                print("It's a draw!") 
                break 
 
            self.switch_player() 
 
if __name__ == "__main__":
    game = Game() 
    game.play()