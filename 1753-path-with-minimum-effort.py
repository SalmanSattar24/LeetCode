# # 1753 - Path With Minimum Effort
#
# Difficulty: Medium
#
# You are a hiker preparing for an upcoming hike. You are given heights, a 2D
# array of size rows x columns, where heights[row][col] represents the height of
# cell (row, col). You are situated in the top-left cell, (0, 0), and you hope to
# travel to the bottom-right cell, (rows-1, columns-1) (i.e., 0-indexed). You can
# move up, down, left, or right, and you wish to find a route that requires the
# minimum effort.
#
# A route's effort is the maximum absolute difference in heights between two
# consecutive cells of the route.
#
# Return the minimum effort required to travel from the top-left cell to the
# bottom-right cell.
#
#
# Example 1:
#
#
#
#
# Input: heights = [[1,2,2],[3,8,2],[5,3,5]] Output: 2 Explanation: The route of
# [1,3,5,3,5] has a maximum absolute difference of 2 in consecutive cells. This is
# better than the route of [1,2,2,2,5], where the maximum absolute difference is
# 3.
#
#
# Example 2:
#
#
#
#
# Input: heights = [[1,2,3],[3,8,4],[5,3,5]] Output: 1 Explanation: The route of
# [1,2,3,4,5] has a maximum absolute difference of 1 in consecutive cells, which
# is better than route [1,3,5,3,5].
#
#
# Example 3:
#
#
# Input: heights = [[1,2,1,1,1],[1,2,1,2,1],[1,2,1,2,1],[1,2,1,2,1],[1,1,1,2,1]]
# Output: 0 Explanation: This route does not require any effort.
#
#
#
# Constraints:
#
#
# rows == heights.length columns == heights[i].length 1 <= rows, columns <= 100 1
# <= heights[i][j] <= 106
#

class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        """
        Finds the minimum effort required to travel from the top-left corner (0, 0)
        to the bottom-right corner (ROWS - 1, COLS - 1) of a grid of heights.
        The effort of a path is the maximum absolute difference in heights between
        consecutive cells along the path. The goal is to minimize this maximum difference.

        Args:
            heights (List[List[int]]): A 2D list of integers representing the height of each cell.

        Returns:
            int: The minimum effort required to reach the bottom-right corner.
        """

        ROWS, COLS = len(heights), len(heights[0])

        def bfs():
            """
            Performs a modified Breadth-First Search (BFS) using a min-heap to explore paths
            with potentially lower effort. The heap prioritizes edges (movements between cells)
            with smaller height differences.
            """
            # Keep track of visited cells to avoid cycles and redundant processing.
            visited = set()

            # Initialize a min-heap to store tuples of (effort, row, column).
            # 'effort' represents the maximum absolute height difference encountered so far
            # to reach the current cell. The heap will prioritize cells with lower effort.
            heap = []
            # Add the starting cell (0, 0) to the heap with an initial effort of 0.
            heappush(heap, (0, 0, 0))

            # Initialize the 'effort' variable. In this context, it will store the maximum
            # effort encountered along the path to the current cell being processed.
            # However, the effort is actually tracked within the heap.
            effort = 0

            # Define the possible movement directions (up, down, left, right).
            directions = [
                [0, 1],  # Right
                [0, -1], # Left
                [1, 0],  # Down
                [-1, 0]  # Up
            ]

            # Continue the BFS as long as there are cells in the heap to explore.
            while heap:
                # Pop the cell with the minimum effort from the heap.
                current_effort, row, col = heappop(heap)

                # If the current cell has already been visited with a lower or equal effort,
                # we can skip it to avoid redundant processing.
                if (row, col) in visited:
                    continue

                # Mark the current cell as visited.
                visited.add((row, col))

                # Update the overall 'effort' encountered so far. This will hold the
                # maximum effort along the path to the current cell.
                effort = max(effort, current_effort)

                # If we have reached the bottom-right corner, the current 'effort' is the
                # minimum effort required to reach the destination, as we are exploring
                # paths in increasing order of their maximum edge effort.
                if (row, col) == (ROWS - 1, COLS - 1):
                    return effort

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
                        # Calculate the effort required to move from the current cell to the neighbor.
                        effort_needed = abs(heights[row][col] - heights[new_row][new_col])

                        # Add the neighbor to the min-heap with the effort required to reach it.
                        # The effort stored in the heap for the neighbor is the maximum effort
                        # encountered along the path to that neighbor.
                        heappush(heap, (effort_needed, new_row, new_col))

            # This return statement should ideally not be reached if a path always exists.
            # It's included for completeness.
            return effort

        # Call the BFS function to find the minimum effort path.
        return bfs()