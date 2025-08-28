# # 787 - Sliding Puzzle
#
# Difficulty: Hard
#
# On an 2 x 3 board, there are five tiles labeled from 1 to 5, and an empty square
# represented by 0. A move consists of choosing 0 and a 4-directionally adjacent
# number and swapping it.
#
# The state of the board is solved if and only if the board is [[1,2,3],[4,5,0]].
#
# Given the puzzle board board, return the least number of moves required so that
# the state of the board is solved. If it is impossible for the state of the board
# to be solved, return -1.
#
#
# Example 1:
#
#
# Input: board = [[1,2,3],[4,0,5]] Output: 1 Explanation: Swap the 0 and the 5 in
# one move.
#
#
# Example 2:
#
#
# Input: board = [[1,2,3],[5,4,0]] Output: -1 Explanation: No number of moves will
# make the board solved.
#
#
# Example 3:
#
#
# Input: board = [[4,1,2],[5,0,3]] Output: 5 Explanation: 5 is the smallest number
# of moves that solves the board. An example path: After move 0: [[4,1,2],[5,0,3]]
# After move 1: [[4,1,2],[0,5,3]] After move 2: [[0,1,2],[4,5,3]] After move 3:
# [[1,0,2],[4,5,3]] After move 4: [[1,2,0],[4,5,3]] After move 5:
# [[1,2,3],[4,5,0]]
#
#
#
# Constraints:
#
#
# board.length == 2 board[i].length == 3 0 <= board[i][j] <= 5 Each value
# board[i][j] is unique.
#

class Solution:
    def slidingPuzzle(self, board: List[List[int]]) -> int:
        # Convert the board to a string representation
        # This makes it easier to compare states and use them in a set
        start_state = ''.join(str(val) for row in board for val in row)

        # The target state we want to reach
        target = '123450'

        # Directions for moving the empty tile (0) up, down, left, and right
        directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]

        # BFS initialization
        # Queue stores tuples of (current state, index of '0', number of moves)
        queue = deque([(start_state, start_state.index('0'), 0)]) 
        
        # Set to keep track of visited states to avoid processing them again
        visited = set([start_state])

        # Perform BFS
        while queue:
            # Dequeue the current state, the index of '0', and the number of moves taken
            cur_state, cur_zero_index, moves = queue.popleft()
            
            # Check if the current state is the target state
            if cur_state == target:
                # Return the number of moves taken to reach the target
                return moves

            # Convert the index of '0' to row and column indices
            zero_row, zero_col = divmod(cur_zero_index, 3)

            # Generate all possible next states by moving the empty tile (0)
            for dr, dc in directions:
                new_row, new_col = zero_row + dr, zero_col + dc

                # Check if the new position is within the bounds of the board
                if 0 <= new_row < 2 and 0 <= new_col < 3:
                    # Calculate the new index of the empty tile (0) in the string representation
                    new_zero_index = new_row * 3 + new_col
                    # Convert the current state (a string) to a list of characters
                    new_state = list(cur_state)
                    # Swap the empty tile (0) with the adjacent tile
                    new_state[cur_zero_index], new_state[new_zero_index] = new_state[new_zero_index], new_state[cur_zero_index]       
                    # Convert the list of characters back to a string
                    new_state = ''.join(new_state)

                    # If the new state has not been visited, add it to the queue and mark it as visited
                    if new_state not in visited:
                        visited.add(new_state)
                        queue.append((new_state, new_zero_index, moves + 1))

        # If the target state is not reached, return -1 to indicate it is unsolvable
        return -1

