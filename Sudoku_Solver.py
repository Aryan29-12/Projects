import time

SAMPLE_PUZZLE = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]
attempts = 0

def display(sudoku):
    print("\nSolved sudoku:")
    for i, row in enumerate(sudoku):
        if i % 3 == 0 and i != 0:
            print("-" * 21)
        line = ""
        for j, val in enumerate(row):
            if j % 3 == 0 and j != 0:
                line += "| "
            line += str(val) + " "
        print(line)

def find(sudoku):
    for i in range(9):
        for j in range(9):
            if sudoku[i][j] == 0:
                return i, j
    return None

def check_validity(sudoku, n, pos):
    row, col = pos
    for i in range(9):
        if sudoku[row][i] == n and i != col:
            return False
    for j in range(9):
        if sudoku[j][col] == n and j != row:
            return False
    x = col // 3
    y = row // 3
    for i in range(y * 3, y * 3 + 3):
        for j in range(x * 3, x * 3 + 3):
            if sudoku[i][j] == n and (i, j) != pos:
                return False
    return True

def solve(sudoku):
    global attempts
    attempts += 1
    f = find(sudoku)
    if not f:
        return True
    row, col = f
    for i in range(1, 10):
        if check_validity(sudoku, i, (row, col)):
            sudoku[row][col] = i
            if solve(sudoku):
                return True
            sudoku[row][col] = 0
    return False

def get_manual_puzzle():
    print("Enter sudoku (9 rows, 9 space-separated numbers, use 0 for blanks):")
    sudoku = []
    for i in range(9):
        row = list(map(int, input().split()))
        sudoku.append(row)
    return sudoku

def main():
    print("Sudoku Solver")
    print("1. Use sample puzzle")
    print("2. Enter my own puzzle")
    choice = input("Choose an option (1/2): ").strip()
    if choice == "2":
        sudoku = get_manual_puzzle()
    else:
        sudoku = [row[:] for row in SAMPLE_PUZZLE]
        print("\nUsing sample puzzle:")
        display(sudoku)
    start = time.time()
    solved = solve(sudoku)
    elapsed = time.time() - start
    if solved:
        display(sudoku)
        print(f"\nSolved in {elapsed:.4f} seconds using {attempts} recursive calls")
    else:
        print("No solution exists for this puzzle")

if __name__ == "__main__":
    main()
