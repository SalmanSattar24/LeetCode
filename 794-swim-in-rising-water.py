# # 794 - Swim in Rising Water
#
# Difficulty: Hard
#
# You are given an n x n integer matrix grid where each value grid[i][j]
# represents the elevation at that point (i, j).
#
# It starts raining, and water gradually rises over time. At time t, the water
# level is t, meaning any cell with elevation less than equal to t is submerged or
# reachable.
#
# You can swim from a square to another 4-directionally adjacent square if and
# only if the elevation of both squares individually are at most t. You can swim
# infinite distances in zero time. Of course, you must stay within the boundaries
# of the grid during your swim.
#
# Return the minimum time until you can reach the bottom right square (n - 1, n -
# 1) if you start at the top left square (0, 0).
#
#
# Example 1:
#
#
# Input: grid = [[0,2],[1,3]] Output: 3 Explanation: At time 0, you are in grid
# location (0, 0). You cannot go anywhere else because 4-directionally adjacent
# neighbors have a higher elevation than t = 0. You cannot reach point (1, 1)
# until time 3. When the depth of water is 3, we can swim anywhere inside the
# grid.
#
#
# Example 2:
#
#
# Input: grid =
# [[0,1,2,3,4],[24,23,22,21,5],[12,13,14,15,16],[11,17,18,19,20],[10,9,8,7,6]]
# Output: 16 Explanation: The final route is shown. We need to wait until time 16
# so that (0, 0) and (4, 4) are connected.
#
#
#
# Constraints:
#
#
# n == grid.length n == grid[i].length 1 <= n <= 50 0 <= grid[i][j] < n2 Each
# value grid[i][j] is unique.
#

class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        """
        Determines the minimum time required to swim from the top-left corner (0, 0)
        to the bottom-right corner (ROWS - 1, COLS - 1) of a grid.
        The 'time' at any point is the maximum elevation encountered so far along the path.
        You can only move to adjacent cells (up, down, left, right).

        Args:
            grid (List[List[int]]): A 2D list of integers representing the elevation at each cell.

        Returns:
            int: The minimum time (maximum elevation encountered) to reach the bottom-right.
        """

        ROWS, COLS = len(grid), len(grid[0])

        def bfs():
            """
            Performs a Breadth-First Search (BFS) using a min-heap to explore cells
            in increasing order of their elevation. This helps in finding the path
            that minimizes the maximum elevation encountered.
            """
            # Keep track of visited cells to avoid cycles.
            visited = set()

            # Initialize a min-heap to store tuples of (elevation, row, column).
            # The heap will always prioritize the cell with the lowest elevation.
            heap = []
            # Add the starting cell (0, 0) to the heap with its elevation.
            heappush(heap, (grid[0][0], 0, 0))

            # Initialize the 'time' which represents the maximum elevation encountered so far.
            # It starts at 0 and will be updated as we move through cells.
            time = 0

            # Define the possible movement directions (up, down, left, right).
            directions = [
                [0, 1],  # Right
                [0, -1], # Left
                [1, 0],  # Down
                [-1, 0]  # Up
            ]

            # Continue the BFS as long as there are cells in the heap to explore.
            while heap:
                # Pop the cell with the minimum elevation from the heap.
                val, row, col = heappop(heap)

                # Mark the current cell as visited.
                visited.add((row, col))

                # Update the 'time' if the current cell's elevation is higher than the current 'time'.
                # 'time' always stores the maximum elevation encountered on the path to the current cell.
                if val > time:
                    time = val

                # If we have reached the bottom-right corner, the current 'time' is the
                # minimum time required, as we have explored cells in increasing order of elevation.
                if (row, col) == (ROWS - 1, COLS - 1):
                    return time

                # Explore the neighbors of the current cell.
                for dr, dc in directions:
                    new_row, new_col = row + dr, col + dc

                    # Check if the new coordinates are within the grid boundaries and 
                    # if the neighbor has not been visited yet.
                    if (
                        0 <= new_row < ROWS and
                        0 <= new_col < COLS and
                        (new_row, new_col) not in visited
                    ):
                        # Add the neighbor to the min-heap with its elevation and coordinates.
                        # The heap will ensure that we explore cells with lower elevations first.
                        heappush(heap, (grid[new_row][new_col], new_row, new_col))

        # Call the BFS function to find the minimum time.
        res = bfs()
        # Return the result.
        return res