# N-Queens Hill Climbing Solver

A Python implementation of the **Hill Climbing** algorithm to solve the classic [N-Queens Problem](https://en.wikipedia.org/wiki/Eight_queens_puzzle) — placing N queens on an N×N chessboard so that no two queens attack each other.

---

## How It Works

The solver uses **steepest-ascent hill climbing**, where at each step it evaluates all possible single-queen moves and picks the one that minimizes the number of attacking pairs (the heuristic cost). The algorithm terminates when it finds a solution (cost = 0) or gets stuck at a local minimum.

### Heuristic
The cost function counts the number of **pairs of queens that are attacking each other** — either in the same column or along the same diagonal. A cost of `0` means a valid solution has been found.

---

## Features

| Feature | Description |
|---|---|
| **Sideways Moves** | Optionally allow moves to states with equal cost to escape flat local minima |
| **Random Restart** | Optionally restart from a new random board when stuck, guaranteeing a solution |
| **Batch Runs** | Run the algorithm N times to gather success rate statistics |
| **Board Visualization** | Prints up to 4 example board configurations step-by-step |

---

## Usage

Run the script directly with Python:

```bash
python Nqueens.py
```

You will be prompted for the following inputs:

1. **Number of runtimes** — How many times to run the algorithm (for statistics)
2. **N** — The number of queens (and board size)
3. **Sideways moves** — `Y` to allow sideways moves, `N` to disable
4. **Random restart** — `Y` to enable random restarts, any other input to disable

### Example Session

```
Enter number for runtimes: 100
Enter a number for N amount of queens: 8
Sideways move? (Y/N): N
Use Random Restart? (Y for Yes, all other inputs for No): N
```

---

## Output

After all runs complete, the program prints:

- **Up to 4 example configurations**, showing the board state at each step along with the heuristic cost
- **Success rate** — fraction of runs that found a solution
- **Number of successes and failures**
- **Average steps** for successful and failed runs
- **Average random restarts** (if restart mode was enabled)

### Example Board Output
```
Move Number: 3
Heuristics: 1
 .  .  .  Q  .  .  .  . 
 .  .  .  .  .  Q  .  . 
 .  Q  .  .  .  .  .  . 
 .  .  .  .  Q  .  .  . 
 .  .  .  .  .  .  Q  . 
 Q  .  .  .  .  .  .  . 
 .  .  Q  .  .  .  .  . 
 .  .  .  .  .  .  .  Q 
```

---

## Algorithm Variants

### Hill Climbing (No Restart)
Runs a single attempt from a random starting board. Stops when a solution is found or no improving move exists.

### Hill Climbing with Sideways Moves
Same as above, but also accepts moves that don't worsen the cost, helping escape plateaus at the risk of cycling.

### Hill Climbing with Random Restart
Restarts from a new random board whenever stuck. Runs indefinitely until a solution is found — guaranteeing success.

---

## Requirements

- Python 3.x
- No external libraries required (uses only the built-in `random` module)

---

## Author

**Suny Yang**
