# # 1099 - Path With Maximum Minimum Value
#
# Difficulty: Medium
#
# Given an m x n integer matrix grid, return the maximum score of a path starting
# at (0, 0) and ending at (m - 1, n - 1) moving in the 4 cardinal directions.
#
# The score of a path is the minimum value in that path.
#
#
# For example, the score of the path 8 → 4 → 5 → 9 is 4.
#
#
#
# Example 1:
#
#
# Input: grid = [[5,4,5],[1,2,6],[7,4,6]] Output: 4 Explanation: The path with the
# maximum score is highlighted in yellow.
#
#
# Example 2:
#
#
# Input: grid = [[2,2,1,2,2,2],[1,2,2,2,1,2]] Output: 2
#
#
# Example 3:
#
#
# Input: grid =
# [[3,4,6,3,4],[0,2,1,1,7],[8,8,3,2,7],[3,2,4,9,8],[4,1,2,0,0],[4,6,5,4,3]]
# Output: 3
#
#
#
# Constraints:
#
#
# m == grid.length n == grid[i].length 1 <= m, n <= 100 0 <= grid[i][j] <= 109
#

class Solution:
    def maximumMinimumPath(self, grid: List[List[int]]) -> int:
        
        visited = set()

        def bfs():

            ROWS, COLS = len(grid), len(grid[0])

            visited = set()

            max_heap = []

            heappush(max_heap, (-grid[0][0], 0, 0))

            directions = [
                [0, 1],
                [0, -1],
                [-1, 0],
                [1, 0]
            ]

            min_val = grid[0][0]

            while max_heap:

                val, row, col = heappop(max_heap)
                visited.add((row, col))
                val = -val

                min_val = min(min_val, val)

                if row == ROWS - 1 and col == COLS - 1:

                    return min_val

                
                for dr, dc in directions:

                    new_row, new_col = row + dr, col + dc

                    if (
                        0 <= new_row < ROWS and
                        0 <= new_col < COLS and 
                        (new_row, new_col) not in visited
                    ):

                        heappush(max_heap, (-grid[new_row][new_col], new_row, new_col))


            return min_val
        
        res = bfs()

        return res