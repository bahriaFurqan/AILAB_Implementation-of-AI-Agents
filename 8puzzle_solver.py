import heapq

class PuzzleNode:
    """
    Represents a single state (configuration) of the 8-puzzle board.
    It stores the board state, the path taken to reach it, and the A* costs.
    """
    def __init__(self, state, parent=None, move=None, g=0, h=0):
        self.state = state  # The board configuration (tuple of 9 integers, 0 is empty)
        self.parent = parent  # Reference to the previous state (for path reconstruction)
        self.move = move  # The specific move (Up, Down, Left, Right) that led to this state
        self.g = g  # Path Cost: Number of moves from the start state to this node
        self.h = h  # Heuristic Cost: Estimated distance to the goal (Manhattan Distance)
        self.f = g + h  # Total Evaluation: f(n) = g(n) + h(n)

    def __lt__(self, other):
        """
        Comparison method for the priority queue (heapq).
        Nodes with a lower 'f' value are prioritized.
        If 'f' values are equal, the node with the higher 'g' (deeper in search) is chosen.
        """
        if self.f == other.f:
            return self.g > other.g
        return self.f < other.f

    def get_neighbors(self):
        """
        Finds the empty tile (0) and generates all possible valid successor states
         (moving tiles adjacent to the empty slot).
        """
        neighbors = []
        zero_pos = self.state.index(0)  # Locate the empty tile
        row, col = divmod(zero_pos, 3)  # Convert flat index to 2D coordinates (0-2)

        # Define possible movements of the empty tile: (row_change, col_change, direction_name)
        moves = [(-1, 0, "Up"), (1, 0, "Down"), (0, -1, "Left"), (0, 1, "Right")]

        for dr, dc, move_name in moves:
            nr, nc = row + dr, col + dc
            # Ensure the move stays within the 3x3 grid boundaries
            if 0 <= nr < 3 and 0 <= nc < 3:
                new_state = list(self.state)
                neighbor_pos = nr * 3 + nc
                # Swap the empty tile with the adjacent tile
                new_state[zero_pos], new_state[neighbor_pos] = new_state[neighbor_pos], new_state[zero_pos]
                neighbors.append((tuple(new_state), move_name))
        
        return neighbors

def manhattan_distance(state, goal_state):
    """
    Heuristic Function h(n): Manhattan Distance.
    Calculates the sum of absolute differences of the row and column
    indices for each tile from its target position in the goal state.
    This heuristic is 'admissible' because it never overestimates the true cost.
    """
    distance = 0
    for i in range(1, 9):  # We only check tiles 1 through 8 (ignore the empty tile)
        current_pos = state.index(i)
        goal_pos = goal_state.index(i)
        
        # Convert flat indices to (row, column) coordinates
        curr_row, curr_col = divmod(current_pos, 3)
        goal_row, goal_col = divmod(goal_pos, 3)
        
        # Add the vertical and horizontal distance to the total
        distance += abs(curr_row - goal_row) + abs(curr_col - goal_col)
    return distance

class AStarSolver:
    """
    Implements the A* Search Algorithm to find the optimal path to the goal.
    """
    def __init__(self, start_state, goal_state):
        self.start_state = tuple(start_state)
        self.goal_state = tuple(goal_state)
        self.open_list = []  # Priority queue of nodes to be explored (Frontier)
        self.closed_set = set()  # Set of states already explored (to avoid cycles)

    def solve(self):
        """
        The core A* search loop.
        Returns the sequence of moves to solve the puzzle, or None if no solution exists.
        """
        # Create the starting node and add it to the priority queue
        h_start = manhattan_distance(self.start_state, self.goal_state)
        start_node = PuzzleNode(self.start_state, g=0, h=h_start)
        heapq.heappush(self.open_list, start_node)

        while self.open_list:
            # Pop the node with the lowest f(n) value from the priority queue
            current_node = heapq.heappop(self.open_list)

            # Check if we have reached the goal state
            if current_node.state == self.goal_state:
                return self.reconstruct_path(current_node)

            # Do not re-explore states we've already visited
            if current_node.state in self.closed_set:
                continue
            
            # Mark the current state as visited
            self.closed_set.add(current_node.state)

            # Explore all possible valid moves from the current state
            for next_state, move in current_node.get_neighbors():
                if next_state in self.closed_set:
                    continue
                
                # Calculate g(n) and h(n) for the neighbor
                g_new = current_node.g + 1  # Each move adds 1 to the path cost
                h_new = manhattan_distance(next_state, self.goal_state)
                neighbor_node = PuzzleNode(next_state, parent=current_node, move=move, g=g_new, h=h_new)
                
                # Add the new neighbor node to the priority queue
                heapq.heappush(self.open_list, neighbor_node)

        return None  # Return None if the search space is exhausted without finding the goal

    def reconstruct_path(self, node):
        """
        Backtracks from the goal node to the start node to build the solution sequence.
        """
        path = []
        while node.parent:
            path.append((node.move, node.state))
            node = node.parent
        return path[::-1] # Reverse to get the path from start to goal

def print_board(state):
    """
    Helper function to display the 3x3 board in a readable grid format.
    """
    for i in range(0, 9, 3):
        print(" ".join(str(x) if x != 0 else "_" for x in state[i:i+3]))

def get_inversions(state):
    """
    Counts 'inversions' in the puzzle. An inversion is when a higher-numbered tile
    appears before a lower-numbered tile in the flattened list (excluding zero).
    """
    flat_state = [x for x in state if x != 0]
    inversions = 0
    for i in range(len(flat_state)):
        for j in range(i + 1, len(flat_state)):
            if flat_state[i] > flat_state[j]:
                inversions += 1
    return inversions

def is_solvable(start_state, goal_state):
    """
    Determines if a puzzle configuration can mathematically reach the goal state.
    For an 8-puzzle, the 'parity' of inversions remains constant through valid moves.
    If the parity of start and goal don't match, the puzzle is unsolvable.
    """
    return get_inversions(start_state) % 2 == get_inversions(goal_state) % 2

def main():
    """
    Entry point for the 8-puzzle agent.
    Defines the problem, checks solvability, and runs the A* solver.
    """
    print("--- 8-Puzzle A* Intelligent Agent ---")
    
    # Define the initial starting configuration (0 represents the empty tile)
    start_state = [1, 2, 3, 4, 0, 5, 7, 8, 6]
    # Define the target goal configuration
    goal_state = [1, 2, 3, 4, 5, 6, 7, 8, 0]

    print("\nInitial State:")
    print_board(start_state)
    print("\nGoal State:")
    print_board(goal_state)

    # Step 1: Check if the puzzle is actually solvable
    if not is_solvable(start_state, goal_state):
        print("\n[Error] The initial state is UNSOLVABLE.")
        print("Reason: The parity of inversions doesn't match the goal state.")
        print("Please ensure the configuration is reachable from the goal.")
        return

    print("\nSolving using A* with Manhattan Distance...\n")

    # Step 2: Initialize and run the A* solver
    solver = AStarSolver(start_state, goal_state)
    path = solver.solve()

    # Step 3: Display results
    if path:
        print(f"Goal Reached in {len(path)} moves!")
        print("-" * 20)
        # Iterate through the sequence of moves and display the board at each step
        for i, (move, state) in enumerate(path):
            print(f"Step {i+1}: Move {move}")
            print_board(state)
            print()
        print(f"Total moves (Cost): {len(path)}")
    else:
        print("No solution found (Search space exhausted).")

if __name__ == "__main__":
    main()