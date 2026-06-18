import random

print("Welcome to Connect Four")
print("-----------------------")

possibleLetters = ["A", "B", "C", "D", "E", "F", "G"]
gameBoard = [["" for _ in range(7)] for _ in range(6)]
rows = 6
cols = 7

def printGameBoard():
    print("\n     A    B    C    D    E    F    G  ", end="")
    for x in range(rows):
        print("\n   +----+----+----+----+----+----+----+")
        print(x, " |", end="")
        for y in range(cols):
            if gameBoard[x][y] == "🔵":
                print("", gameBoard[x][y], end=" |")
            elif gameBoard[x][y] == "🔴":
                print("", gameBoard[x][y], end=" |")
            else:
                print("     ", end="|")
    print("\n   +----+----+----+----+----+----+----+")

def modifyTurn(row, col, turn):
    gameBoard[row][col] = turn

def getAvailableRow(col):
    for row in reversed(range(rows)):
        if gameBoard[row][col] == "":
            return row
    return -1

def checkWin(turn):
    # Horizontal
    for r in range(rows):
        for c in range(cols - 3):
            if gameBoard[r][c] == gameBoard[r][c+1] == gameBoard[r][c+2] == gameBoard[r][c+3] == turn:
                return True
    # Vertical
    for r in range(rows - 3):
        for c in range(cols):
            if gameBoard[r][c] == gameBoard[r+1][c] == gameBoard[r+2][c] == gameBoard[r+3][c] == turn:
                return True
    # Diagonal (\)
    for r in range(rows - 3):
        for c in range(cols - 3):
            if gameBoard[r][c] == gameBoard[r+1][c+1] == gameBoard[r+2][c+2] == gameBoard[r+3][c+3] == turn:
                return True
    # Diagonal (/)
    for r in range(3, rows):
        for c in range(cols - 3):
            if gameBoard[r][c] == gameBoard[r-1][c+1] == gameBoard[r-2][c+2] == gameBoard[r-3][c+3] == turn:
                return True
    return False

def isDraw():
    for r in range(rows):
        for c in range(cols):
            if gameBoard[r][c] == "":
                return False
    return True

# Game loop
turnCounter = 0
playerSymbols = ["🔴", "🔵"]

while True:
    printGameBoard()
    currentPlayer = turnCounter % 2
    currentSymbol = playerSymbols[currentPlayer]

    print(f"\nPlayer {currentPlayer + 1} ({currentSymbol}), choose a column (A-G): ")
    colInput = input().upper()

    if colInput not in possibleLetters:
        print("Invalid column. Please choose from A-G.")
        continue

    col = possibleLetters.index(colInput)
    row = getAvailableRow(col)

    if row == -1:
        print("Column full! Try a different one.")
        continue

    modifyTurn(row, col, currentSymbol)

    if checkWin(currentSymbol):
        printGameBoard()
        print(f"\n🎉 Player {currentPlayer + 1} ({currentSymbol}) wins!")
        break

    if isDraw():
        printGameBoard()
        print("\nIt's a draw! 🟰")
        break

    turnCounter += 1
