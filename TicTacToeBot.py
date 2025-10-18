import random

grid = [[None, None, None],
        [None, None, None],
        [None, None, None]]

ai = "X"
human = "O"

def change(grid):
    count = 1
    array_1d = []
    for row in grid:
        for cell in row:
            if cell is None:
                array_1d.append(count)
            else:
                array_1d.append(cell)
            count += 1
    return array_1d

def to_grid(array):
    return [array[0:3], array[3:6], array[6:9]]

def getemptyindexes(newarray):
    emptyarray = []
    for i, val in enumerate(newarray):
        if isinstance(val, int):
            emptyarray.append(i)
    return emptyarray

def check(board, currentMark):
    grid = to_grid(board)
    for i in range(3):
        if grid[i][0] == grid[i][1] == grid[i][2] == currentMark:
            return True
        if grid[0][i] == grid[1][i] == grid[2][i] == currentMark:
            return True
    if grid[0][0] == grid[1][1] == grid[2][2] == currentMark:
        return True
    if grid[0][2] == grid[1][1] == grid[2][0] == currentMark:
        return True
    return False

def minimax(currentBoardState, currentMark):
    emptyIndexes = getemptyindexes(currentBoardState)
    if check(currentBoardState, human):
        return {"score": -1}
    elif check(currentBoardState, ai):
        return {"score": 1}
    elif len(emptyIndexes) == 0:
        return {"score": 0}

    allTestPlay = []

    for i in emptyIndexes:
        currentPlay = {}
        currentPlay["index"] = currentBoardState[i]
        currentBoardState[i] = currentMark
        if currentMark == ai:
            result = minimax(currentBoardState, human)
        else:
            result = minimax(currentBoardState, ai)
        currentPlay["score"] = result["score"]
        currentBoardState[i] = currentPlay["index"]
        allTestPlay.append(currentPlay)

    if currentMark == ai:
        bestScore = -2
        bestPlay = None
        for play in allTestPlay:
            if play["score"] > bestScore:
                bestScore = play["score"]
                bestPlay = play
    else:
        bestScore = 2
        bestPlay = None
        for play in allTestPlay:
            if play["score"] < bestScore:
                bestScore = play["score"]
                bestPlay = play

    return bestPlay

def print_grid(board):
    grid = to_grid(board)
    for row in grid:
        print(row)
    print()

def main(grid):
    print("The bot is always X")
    currentBoardState = change(grid)
    players = ["AI", "Player"]
    turn = random.choice(players)
    print("Starter:", turn)

    while True:
        print_grid(currentBoardState)
        if check(currentBoardState, ai):
            print("AI wins!")
            break
        elif check(currentBoardState, human):
            print("Player wins!")
            break
        elif len(getemptyindexes(currentBoardState)) == 0:
            print("It's a tie!")
            break

        if turn == "Player":
            move = int(input("Choose a cell (1–9): "))
            if move < 1 or move > 9 or not isinstance(currentBoardState[move - 1], int):
                print("Invalid move, try again.")
                continue
            currentBoardState[move - 1] = human
            turn = "AI"
        else:
            bestPlayInfo = minimax(currentBoardState, ai)
            bestMove = bestPlayInfo["index"]
            currentBoardState[bestMove - 1] = ai
            turn = "Player"

main(grid)
