# # 2375 - Minimum Obstacle Removal to Reach Corner
#
# Difficulty: Hard
#
# You are given a 0-indexed 2D integer array grid of size m x n. Each cell has one
# of two values:
#
#
# 0 represents an empty cell, 1 represents an obstacle that may be removed.
#
#
# You can move up, down, left, or right from and to an empty cell.
#
# Return the minimum number of obstacles to remove so you can move from the upper
# left corner (0, 0) to the lower right corner (m - 1, n - 1).
#
#
# Example 1:
#
#
# Input: grid = [[0,1,1],[1,1,0],[1,1,0]] Output: 2 Explanation: We can remove the
# obstacles at (0, 1) and (0, 2) to create a path from (0, 0) to (2, 2). It can be
# shown that we need to remove at least 2 obstacles, so we return 2. Note that
# there may be other ways to remove 2 obstacles to create a path.
#
#
# Example 2:
#
#
# Input: grid = [[0,1,0,0,0],[0,1,0,1,0],[0,0,0,1,0]] Output: 0 Explanation: We
# can move from (0, 0) to (2, 4) without removing any obstacles, so we return 0.
#
#
#
# Constraints:
#
#
# m == grid.length n == grid[i].length 1 <= m, n <= 105 2 <= m * n <= 105
# grid[i][j] is either 0 or 1. grid[0][0] == grid[m - 1][n - 1] == 0
#

class Solution:
    def minimumObstacles(self, grid: List[List[int]]) -> int:
        
        # Get the number of rows and columns in the grid
        ROWS, COLS = len(grid), len(grid[0])
        # Define the possible directions of movement: down, up, right, left
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        ''' Greedy BFS '''

        # Alternative approach using a greedy BFS
        def greedy_bfs(start):
            # Initialize a deque for BFS with the starting point (0, 0) and 0 obstacles removed
            queue = deque([(0, 0, 0)])  # (obstacle, row, col)
            
            # Initialize a set to keep track of visited nodes
            visited = set()
            visited.add((start[0], start[1]))

            while queue:
                # Pop the leftmost node from the deque
                obstacle, row, col = queue.popleft()

                # If we have reached the bottom-right corner, return the number of obstacles removed
                if (row, col) == (ROWS - 1, COLS - 1):
                    return obstacle
                
                # Explore the neighboring cells
                for dr, dc in directions:
                    nr, nc = row + dr, col + dc

                    # Check if the neighbor is within the grid bounds and not visited
                    if 0 <= nr < ROWS and 0 <= nc < COLS and (nr, nc) not in visited:
                        visited.add((nr, nc))
                        # If the neighbor is an obstacle, append it to the right of the deque
                        if grid[nr][nc] == 1:
                            queue.append((obstacle + grid[nr][nc], nr, nc))
                        # If the neighbor is not an obstacle, append it to the left of the deque
                        else:
                            queue.appendleft((obstacle + grid[nr][nc], nr, nc))
            
            # If there's no path to the destination, return -1 (though this case should not occur)
            return -1
        
        # Call the greedy_bfs function starting from (0, 0)
        return greedy_bfs((0, 0))



        ''' Dijkstra's Algorithm '''
        
        
        def dijkstra(start):
            # Initialize a priority queue (min-heap) with the starting point (0, 0) and 0 obstacles removed
            heap = [(0, 0, 0)]  # (obstacle, row, col)
            
            # Initialize a set to keep track of visited nodes
            visited = set()
            visited.add((start[0], start[1]))

            while heap:
                # Pop the node with the smallest number of obstacles removed
                obstacle, row, col = heapq.heappop(heap)

                # If we have reached the bottom-right corner, return the number of obstacles removed
                if (row, col) == (ROWS - 1, COLS - 1):
                    return obstacle
                
                # Explore the neighboring cells
                for dr, dc in directions:
                    nr, nc = row + dr, col + dc

                    # Check if the neighbor is within the grid bounds and not visited
                    if 0 <= nr < ROWS and 0 <= nc < COLS and (nr, nc) not in visited:
                        visited.add((nr, nc))
                        # Push the neighbor into the heap with the updated number of obstacles removed
                        heapq.heappush(heap, (obstacle + grid[nr][nc], nr, nc))
            
            # If there's no path to the destination, return -1 (though this case should not occur)
            return -1
        
        # Call the dijkstra function starting from (0, 0)
        return dijkstra((0, 0))