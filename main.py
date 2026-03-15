import random

board = [" ", " ", " ",
         " ", " ", " ",
         " ", " ", " "]

def display_board():
    print()
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])
    print()

#function to check if someone won
def check_winner(player):
    win_conditions = [
        [0,1,2], [3,4,5], [6,7,8], #rows
        [0,3,6], [1,4,7], [2,5,8], #columns
        [0,4,8], [2,4,6] #diagonals
    ]

    for condition in win_conditions:
        if board[condition[0]] == player and \
        board[condition[1]] == player and \
        board[condition[2]] == player:
            return True
    return False

#function to check if board is full
def draw():
    return " " not in board

def ai_move():
    empty_positions = []
    for i in range(len(board)):
        if board[i] == " ":
            empty_positions.append(i)
    move = random.choice(empty_positions)
    return move

#choose who starts
player_symbol = input("Choose your symbol(X/O): ").upper()
if player_symbol == "X":
    ai_symbol = "O"
else:
    ai_symbol = "X"
current_player = "X"

while True:
    display_board()
    if current_player == player_symbol: #player turn
        position = int(input(f"Your turn {player_symbol}. Choose a position between 1 - 9")) - 1
        if board[position] != " ":
            print("position already taken. Try Again!")
            continue
        board[position] = player_symbol
    else: #AI turn
        position = ai_move()
        board[position] = ai_symbol
        print(f"Ai chose number {position + 1}")

    #check winner
    if check_winner(current_player):
        display_board()
        if current_player == player_symbol:
            print("you win! ")
        else:
            print("AI wins!")
        break
    #check draw
    if draw():
        display_board()
        print("its a draww!")
        break
    #switching user
    current_player = ai_symbol if current_player == player_symbol else player_symbol

