# 8-Puzzle Solver: Goal-Based Intelligent Agent

This project implements a **Goal-Based Intelligent Agent** to solve the classic **8-Puzzle Problem** using the **A* Search Algorithm**.

## 🧩 Project Overview
The 8-puzzle is a sliding puzzle consisting of a 3x3 grid of numbered square tiles (1-8) and one empty space (represented as `_` or `0`). The objective is to move the tiles from an initial configuration to a specific goal state with the minimum number of moves.

### Goal-Based Agent
A goal-based agent is an AI that acts to achieve a specific target state. In this project, the agent:
1.  **Perceives** the current board state.
2.  **Generates** valid successor states (potential moves).
3.  **Evaluates** states using a heuristic to intelligently move toward the goal.

---

## 🚀 Key Algorithms & Concepts

### 1. A* Search Algorithm
A* is a pathfinding and graph traversal algorithm that is complete and optimal. It uses an evaluation function $f(n)$ to decide which state to explore next:
$$f(n) = g(n) + h(n)$$
-   **$g(n)$**: The cost (number of moves) spent to reach the current state from the start.
-   **$h(n)$**: The estimated cost to reach the goal from the current state (Heuristic).

### 2. Manhattan Distance Heuristic
We use the **Manhattan Distance** as our heuristic $h(n)$. It is calculated by summing the vertical and horizontal distances of each tile from its target position.
-   **Admissibility**: This heuristic is admissible because it never overestimates the actual number of moves needed (a tile must move at least its Manhattan distance to reach its goal).
-   **Consistency**: It ensures that $f(n)$ never decreases along any path, leading to an optimal solution.

### 3. Solvability Check (Inversion Parity)
Not all 8-puzzle configurations are solvable. We use **Inversion Parity** to detect unsolvable states before starting the search:
-   An **inversion** is when a larger number appears before a smaller number in the flattened board.
-   In an 8-puzzle, a state is solvable only if its inversion count has the same parity (even or odd) as the goal state.

---

## 🛠️ Implementation Details

-   **Language**: Python 3
-   **State Representation**: Flat list of 9 integers.
-   **Search Structure**: Priority Queue (`heapq`) for the frontier and a `set` for visited states.
-   **Tie-breaking**: If two states have the same $f(n)$, the agent prioritizes the one deeper in the search tree ($higher g(n)$).

---

## 🏃 How to Run

1.  Ensure you have Python installed.
2.  Run the script:
    ```powershell
    python 8puzzle_solver.py
    ```

---

## 📊 Sample Output
```text
--- 8-Puzzle A* Intelligent Agent ---

Initial State:
1 2 3
4 _ 5
7 8 6

Goal State:
1 2 3
4 5 6
7 8 _

Solving using A* with Manhattan Distance...

Goal Reached in 2 moves!
--------------------
Step 1: Move Right
1 2 3
4 5 _
7 8 6

Step 2: Move Down
1 2 3
4 5 6
7 8 _

Total moves (Cost): 2
```
