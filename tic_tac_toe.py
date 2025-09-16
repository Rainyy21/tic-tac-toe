# this make the empty board
def createBoard():
    return [[' ' for _ in range(3) ] for _ in range(3)]

#this will print the board
def printBoard(board):
    for row in board:
        print("|".join(row))
        print("-" * 5 )

# this will get player move
def get_player_move(player, board):
    while True:
        try:
            row = int(input(f"player {player} , enter row(0,1,2):"))
            col = int(input(f"player {player} , enter column(0,1,2):"))
            if 0 <= row <= 2 and 0 <= col <= 2 and board[row][col] == ' ':
                return row , col
            else:
                print("the number you enter is not in the range please try again")
        except ValueError:
            print("that is the wrong input. Please enter a valid number")

# check if their any win
def checkWin(board , player):
    for row in board:
        if all(cell == player for cell in row):
            return True
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True
    if(board[0][0] == player and board[1][1] == player and board[2][2] == player) or \
        (board[0][2] == player and board[1][1] == player and board[2][0] == player):
        return True
    return False

# check if there any empty space
def checkDraw(board):
    for row in board:
        if ' ' in row:
            return False
    return True


def play_game():
    board = createBoard()
    current_player = "X"
    game_over = False

    while not game_over :
        printBoard(board)
        row, col = get_player_move(current_player, board)
        board[row][col] = current_player

        if checkWin(board , current_player):
            printBoard(board)
            print(f"Player {current_player} win!")
            game_over = True
        elif checkDraw(board):
            printBoard(board)
            print("It a draw!")
            game_over= True
        else:
            current_player = "O" if current_player == "X" else "X"



# the start of the game
if __name__ == "__main__":
    play_game()