# # 921 - Spiral Matrix III
#
# Difficulty: Medium
#
# You start at the cell (rStart, cStart) of an rows x cols grid facing east. The
# northwest corner is at the first row and column in the grid, and the southeast
# corner is at the last row and column.
#
# You will walk in a clockwise spiral shape to visit every position in this grid.
# Whenever you move outside the grid's boundary, we continue our walk outside the
# grid (but may return to the grid boundary later.). Eventually, we reach all rows
# * cols spaces of the grid.
#
# Return an array of coordinates representing the positions of the grid in the
# order you visited them.
#
#
# Example 1:
#
#
# Input: rows = 1, cols = 4, rStart = 0, cStart = 0 Output:
# [[0,0],[0,1],[0,2],[0,3]]
#
#
# Example 2:
#
#
# Input: rows = 5, cols = 6, rStart = 1, cStart = 4 Output: [[1,4],[1,5],[2,5],[2,
# 4],[2,3],[1,3],[0,3],[0,4],[0,5],[3,5],[3,4],[3,3],[3,2],[2,2],[1,2],[0,2],[4,5]
# ,[4,4],[4,3],[4,2],[4,1],[3,1],[2,1],[1,1],[0,1],[4,0],[3,0],[2,0],[1,0],[0,0]]
#
#
#
# Constraints:
#
#
# 1 <= rows, cols <= 100 0 <= rStart < rows 0 <= cStart < cols
#

class Solution:
    def spiralMatrixIII(self, rows: int, cols: int, rStart: int, cStart: int) -> List[List[int]]:
        # Initialize movement directions (right, down, left, up)
        directions = [
            [0, 1],   # Right
            [1, 0],   # Down
            [0, -1],  # Left
            [-1, 0]   # Up
        ]
        
        # Current position
        row, col = rStart, cStart      # Start position
        direction = 0                  # Start moving right
        steps = 1                      # Initial step count
        result = []                    # Store valid positions

        # Continue until we've found all valid positions
        while len(result) < rows * cols:
            # Make 2 turns per step size
            for turns in range(2):
                # Move 'steps' times in current direction
                for s in range(steps):
                    # Add position if within bounds
                    if (0 <= row < rows and 0 <= col < cols):
                        result.append([row, col])
                    
                    # Calculate next position
                    dr, dc = directions[direction]
                    row, col = row + dr, col + dc

                # Change direction after steps complete
                direction = (direction + 1) % 4
            
            # Increase step size after 2 turns
            steps += 1

        return result

