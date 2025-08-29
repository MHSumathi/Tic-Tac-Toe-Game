def print_board(b):
    print("\n")
    print(f" {b[0]} | {b[1]} | {b[2]} ")
    print("---+---+---")
    print(f" {b[3]} | {b[4]} | {b[5]} ")
    print("---+---+---")
    print(f" {b[6]} | {b[7]} | {b[8]} ")
    print("\n")

def winner(b):
    lines = [
        (0,1,2),(3,4,5),(6,7,8),   # rows
        (0,3,6),(1,4,7),(2,5,8),   # cols
        (0,4,8),(2,4,6)            # diagonals
    ]
    for i,j,k in lines:
        if b[i] != " " and b[i] == b[j] == b[k]:
            return b[i]
    return None

def is_draw(b):
    return all(cell != " " for cell in b) and winner(b) is None

def valid_moves(b):
    return [i for i,c in enumerate(b) if c == " "]

def place(b, idx, sym):
    nb = b[:]
    nb[idx] = sym
    return nb

def human_move(b):
    while True:
        move = input("Choose a cell (1-9): ").strip()
        if move.isdigit():
            idx = int(move) - 1
            if 0 <= idx <= 8 and b[idx] == " ":
                return idx
        print("Invalid move. Try again.")

def computer_move(b, my="O", opp="X"):
    # 1. Try to win
    for idx in valid_moves(b):
        if winner(place(b, idx, my)) == my:
            return idx
    # 2. Block opponent
    for idx in valid_moves(b):
        if winner(place(b, idx, opp)) == opp:
            return idx
    # 3. Take center
    if 4 in valid_moves(b):
        return 4
    # 4. Take a corner
    for idx in [0,2,6,8]:
        if idx in valid_moves(b):
            return idx
    # 5. Take a side
    for idx in [1,3,5,7]:
        if idx in valid_moves(b):
            return idx
    # 6. Fallback
    return valid_moves(b)[0]

def game(two_players=False):
    board = [" "] * 9
    current = "X"  
    print("Board positions:")
    print(" 1 | 2 | 3 ")
    print("---+---+---")
    print(" 4 | 5 | 6 ")
    print("---+---+---")
    print(" 7 | 8 | 9 ")
    print_board(board)

    while True:
        if two_players or current == "X":
            print(f"Player {current}'s turn.")
            idx = human_move(board)
        else:
            print("Computer's turn (O).")
            idx = computer_move(board, my="O", opp="X")

        board[idx] = current
        print_board(board)

        w = winner(board)
        if w:
            if two_players or w == "X":
                print(f"Player {w} wins! ")
            else:
                print("Computer (O) wins! ")
            break
        if is_draw(board):
            print("It's a draw! ")
            break

        current = "O" if current == "X" else "X"

def main():
    print("=== TIC TAC TOE ===")
    print("1) Play vs Computer")
    print("2) Two Players")
    choice = input("Select mode (1/2): ").strip()
    if choice == "2":
        game(two_players=True)
    else:
        game(two_players=False)

if __name__ == "__main__":
    main()
