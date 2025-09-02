import random

def display_board(board):
    print("\n")
    print(f"{board[0]} | {board[1]} | {board[2]}")
    print("--+---+--")
    print(f"{board[3]} | {board[4]} | {board[5]}")
    print("--+---+--")
    print(f"{board[6]} | {board[7]} | {board[8]}")
    print("\n")

def player_move(board):
    # TODO: Handle invalid inputs (e.g., non-integer, out-of-range numbers)
    move = int(input("Choose your move (1-9): ")) - 1
    if board[move] == " ":
        board[move] = "X"
    else:
        print("Invalid move. Try again.")
        player_move(board)

def computer_move(board):
    # TODO: Improve the computer's strategy (e.g., block the player's winning move)
    available_moves = [i for i, spot in enumerate(board) if spot == " "]
    move = random.choice(available_moves)
    board[move] = "O"

def check_winner(board):
    # TODO: Implement win condition checks for rows, columns, and diagonals
    # TODO: Check for a tie (no empty spaces left)
    pass

def main():
    # TODO: Allow the player to choose their symbol ('X' or 'O')
    board = [" "] * 9
    while True:
        display_board(board)
        player_move(board)
        if check_winner(board):
            display_board(board)
            print("You win!")
            break
        computer_move(board)
        if check_winner(board):
            display_board(board)
            print("Computer wins!")
            break

main()