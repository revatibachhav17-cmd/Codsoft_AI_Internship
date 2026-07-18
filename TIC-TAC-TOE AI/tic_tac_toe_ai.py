import math
import time

board = [" " for i in range(9)]

def show_board():
    print("\n")
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()


def winner(player):
    win_patterns = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]

    return any(all(board[i] == player for i in pattern)
               for pattern in win_patterns)


def draw():
    return " " not in board


def minimax(is_ai):

    if winner("O"):
        return 1

    if winner("X"):
        return -1

    if draw():
        return 0


    if is_ai:
        best = -math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(False)
                board[i] = " "

                best = max(best, score)

        return best


    else:
        best = math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(True)
                board[i] = " "

                best = min(best, score)

        return best



def ai_move():

    print("AI is thinking", end="")

    for i in range(3):
        print(".", end="", flush=True)
        time.sleep(0.5)

    best_score = -math.inf
    move = 0


    for i in range(9):

        if board[i] == " ":

            board[i] = "O"
            score = minimax(False)
            board[i] = " "

            if score > best_score:
                best_score = score
                move = i


    board[move] = "O"



print("\n🎮 TIC TAC TOE AI GAME 🎮")
name = input("Enter your name: ")

print("\nYou are ❌")
print("AI is ⭕")

print("""
Positions:

1 | 2 | 3
---------
4 | 5 | 6
---------
7 | 8 | 9
""")


while True:

    show_board()

    try:
        user = int(input(f"{name}, choose position: ")) - 1

        if board[user] != " ":
            print("Position already used!")
            continue

        board[user] = "X"


    except:
        print("Enter number 1-9")
        continue


    if winner("X"):
        show_board()
        print("🎉 Congratulations", name, "You Win!")
        break


    if draw():
        show_board()
        print("🤝 Match Draw!")
        break


    ai_move()


    if winner("O"):
        show_board()
        print("🤖 AI Wins! Better luck next time.")
        break