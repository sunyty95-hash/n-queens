# By Suny Yang
# This is a program that uses hill climbing to solve the N-Queens Problem
import random


# Class for NQueens
class Nqueens:
    def __init__(self, n, sideways):
        self.n = n
        self.queens = self.createQueens()
        self.cost = heuristic(self.queens)
        self.sideways = sideways

    # Create a dictionary for queen and their respective column and rows
    def createQueens(self):
        queens = {}

        for row in range(self.n):
            col = random.randint(0, self.n - 1)
            queens[row] = (row, col)

        return queens


# ---------------------------------------------------------------------------------------------------------------------------------------------


# Calculates costs
def heuristic(queens):
    cost = 0
    length = len(queens)

    for i in range(length):
        row, col = queens[i]

        for j in range(i + 1, length):
            nextRow, nextCol = queens[j]

            if nextCol == col or abs(nextCol - col) == abs(nextRow - row):
                cost += 1
    return cost


# Returns the best successor based on cost
def bestSuccessor(cost, n, queens, sideways, queensList):
    bestCost = cost
    bestQueens = queens.copy()
    sidewaysMove = False

    for i in range(n):
        row, col = queens[i]

        for new_col in range(n):
            if new_col != col:
                successorQueens = queens.copy()
                successorQueens[i] = (row, new_col)

                if successorQueens in queensList:
                    continue

                successorCost = heuristic(successorQueens)

                if successorCost == 0:
                    bestCost = successorCost
                    bestQueens = successorQueens.copy()
                    sidewaysMove = False

                    return bestCost, bestQueens, sidewaysMove

                elif successorCost < bestCost:
                    bestCost = successorCost
                    bestQueens = successorQueens.copy()
                    sidewaysMove = False

                elif successorCost == bestCost and sideways:
                    bestCost = successorCost
                    bestQueens = successorQueens.copy()
                    sidewaysMove = True

    return bestCost, bestQueens, sidewaysMove


# Hillclimb function with no restarts
def hillClimb(n, sideways=False):
    sidewaysCount = 0

    queensMoveList = []
    heuristicList = []

    nqueens = Nqueens(n, sideways)
    steps = 0

    queensMoveList.append(nqueens.queens)
    heuristicList.append(nqueens.cost)

    while True:
        newCost, newQueens, sidewaysMove = bestSuccessor(nqueens.cost, nqueens.n, nqueens.queens, sideways, queensMoveList)

        queensMoveList.append(newQueens)
        heuristicList.append(newCost)

        if newCost == 0:
            # print("\nSolution found.")
            return True, steps, newCost, newQueens, queensMoveList, heuristicList

        elif newCost == nqueens.cost:
            if sideways and sidewaysMove:  # and sidewaysCount < maxSideways:
                # print(f"\nStuck at local minimum with cost: {newCost}")
                sidewaysCount += 1
            else:
                break

        steps += 1
        # if steps % 100 == 0:
        #     print(f"Steps: {steps}")
        #     print(f"\nSideways count: {sidewaysCount}")

        if newCost < nqueens.cost:
            sidewaysCount = 0

        nqueens.cost, nqueens.queens = newCost, newQueens

    # print(f"Failed to find a solution after {start} restarts.")
    return False, steps, newCost, newQueens, queensMoveList, heuristicList


# Hillclimb function with restart
def hillClimbRestart(n, sideways=False):
    sidewaysCount = 0
    restart = 0

    while True:
        queensMoveList = []
        heuristicList = []
        nqueens = Nqueens(n, sideways)
        restart += 1
        steps = 0

        queensMoveList.append(nqueens.queens)
        heuristicList.append(nqueens.cost)

        while True:
            newCost, newQueens, sidewaysMove = bestSuccessor(nqueens.cost, nqueens.n, nqueens.queens, sideways, queensMoveList)
            queensMoveList.append(newQueens)
            heuristicList.append(newCost)

            if newCost == 0:
                # print("\nSolution found.")
                queensMoveList.append(newQueens)
                return True, steps, newCost, newQueens, restart, queensMoveList, heuristicList

            elif newCost == nqueens.cost:
                if sideways and sidewaysMove:  # and sidewaysCount < maxSideways:
                    # print(f"\nStuck at local minimum with cost: {newCost}")
                    sidewaysCount += 1
                else:
                    break

            steps += 1
            # if steps % 100 == 0:
            #     print(f"Steps: {steps}")
            #     print(f"\nSideways count: {sidewaysCount}")

            if newCost < nqueens.cost:
                sidewaysCount = 0

            nqueens.cost, nqueens.queens = newCost, newQueens


# Creates board based on the queens dictionary
def buildBoard(n, queens):
    board = [[" . "] * n for _ in range(n)]

    for row, col in queens.values():
        board[row][col] = " Q "

    return board


# ---------------------------------------------------------------------------------------------------------------------------------------------


while True:

    successes = 0
    successSteps = 0
    failedSteps = 0
    totalRestarts = 0

    moveList = []
    stepsList = []
    resultList = []
    costList = []

    while True:
        runTime = int(input('\nEnter number for runtimes: '))
        if runTime <= 0:
            print("\nInvalid input")
        else:
            break

    while True:
        n = int(input('Enter a number for N amount of queens: '))

        if n <= 0:
            print("\nInvalid input")
        else:
            break

    while True:
        sideways = input('Sideways move? (Y/N) :')
        # sideways = False

        if sideways.capitalize() == 'Y':
            sideways = True
            # maxSideways = int(input("\nEnter a number for maximum number of sideways attempt (Recommend 10-15): "))
            break
        elif sideways.capitalize() == 'N':
            sideways = False
            break
        else:
            print('Invalid input\n')

    restart = input('Use Random Restart? (Y for Yes, all other inputs for No): ')

    for i in range(runTime):

        if restart.capitalize() == 'Y':
            success, steps, cost, queens, restarts, queensList, heuristicList = hillClimbRestart(n, sideways)
            totalRestarts += restarts
            if sideways:
                queensList.pop()
            else:
                steps += 2
        else:
            success, steps, cost, queens, queensList, heuristicList = hillClimb(n, sideways)

        if sideways:
            steps += 1

        if success:
            successes += 1
            if not sideways and restart.capitalize() != 'Y':
                steps += 1
            successSteps += steps
        else:
            failedSteps += steps

        if not sideways and not success:
            queensList.pop()

        if len(moveList) < 4:
            moveList.append(queensList)
            stepsList.append(steps)
            resultList.append(success)
            costList.append(heuristicList)

    configNumber = 1
    for moveQueens, steps, result, heuristicCosts in zip(moveList, stepsList, resultList, costList):
        moveNumber = 0

        print("\n**************************************************\n\n")
        print(f"Configuration: {configNumber}")
        print(f"Steps: {steps}")
        print(f"Result: {result}\n")
        for queenz, heuristicCost in zip(moveQueens, heuristicCosts):
            print(f"Move Number: {moveNumber}")
            print(f"Heuristics: {heuristicCost}")
            moveNumber += 1
            board = buildBoard(n, queenz)
            for row in board:
                print("".join(row))
            print("------------------------")
        configNumber += 1

    print(f"\nSuccess rates: {successes / runTime}")
    print(f"Number of successes: {successes}")
    print(f"Number of failures: {runTime - successes}\n")

    if restart.capitalize() == 'Y':
        print(f"Average Random Restarts: {totalRestarts / runTime}")

    if successes != 0:
        print(f"Number of average success steps: {successSteps / successes}")

    if runTime != successes:
        print(f"Number of average failed steps: {failedSteps / (runTime - successes)}\n")

    again = input('Continue? (Y/N): ')

    if again.capitalize() == 'N':
        break
