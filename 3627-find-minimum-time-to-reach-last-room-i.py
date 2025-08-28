# # 3627 - Find Minimum Time to Reach Last Room I
#
# Difficulty: Medium
#
# There is a dungeon with n x m rooms arranged as a grid.
#
# You are given a 2D array moveTime of size n x m, where moveTime[i][j] represents
# the minimum time in seconds after which the room opens and can be moved to. You
# start from the room (0, 0) at time t = 0 and can move to an adjacent room.
# Moving between adjacent rooms takes exactly one second.
#
# Return the minimum time to reach the room (n - 1, m - 1).
#
# Two rooms are adjacent if they share a common wall, either horizontally or
# vertically.
#
#
# Example 1:
#
#
# Input: moveTime = [[0,4],[4,4]]
#
# Output: 6
#
# Explanation:
#
# The minimum time required is 6 seconds.
#
#
# At time t == 4, move from room (0, 0) to room (1, 0) in one second. At time t ==
# 5, move from room (1, 0) to room (1, 1) in one second.
#
#
#
# Example 2:
#
#
# Input: moveTime = [[0,0,0],[0,0,0]]
#
# Output: 3
#
# Explanation:
#
# The minimum time required is 3 seconds.
#
#
# At time t == 0, move from room (0, 0) to room (1, 0) in one second. At time t ==
# 1, move from room (1, 0) to room (1, 1) in one second. At time t == 2, move from
# room (1, 1) to room (1, 2) in one second.
#
#
#
# Example 3:
#
#
# Input: moveTime = [[0,1],[1,2]]
#
# Output: 3
#
#
#
# Constraints:
#
#
# 2 <= n == moveTime.length <= 50 2 <= m == moveTime[i].length <= 50 0 <=
# moveTime[i][j] <= 109
#

class Solution:
    def minTimeToReach(self, moveTime: List[List[int]]) -> int:
        
        # Get the number of rows and columns in the moveTime
        ROWS, COLS = len(moveTime), len(moveTime[0])

        def dijkstra(start):
            # Initialize a priority queue (min-heap) with the starting point (0, 0) and time 0
            heap = [(0, start[0], start[1])]

            # Initialize a set to keep track of visited nodes
            visited = set()
            visited.add((start[0], start[1]))

            while heap:
                # Pop the node with the smallest time
                time, row, col = heapq.heappop(heap)

                # If we have reached the bottom-right corner, return the time
                if (row, col) == (ROWS - 1, COLS - 1):
                    return time
                
                # Define the possible neighbors (down, up, right, left)
                neighbors = [(row + 1, col), (row - 1, col), (row, col + 1), (row, col - 1)]

                for nr, nc in neighbors:
                    # Check if the neighbor is within the moveTime bounds and not visited
                    if 0 <= nr < ROWS and 0 <= nc < COLS and (nr, nc) not in visited:
                        
                        # Calculate the earliest time we can visit the neighbor cell
                        new_time = max(time + 1, moveTime[nr][nc] + 1)

                        # Push the neighbor into the heap with the updated time
                        heapq.heappush(heap, (new_time, nr, nc))
                        
                        # Mark the neighbor as visited
                        visited.add((nr, nc))
            

        # Call the dijkstra function starting from (0, 0)
        return dijkstra((0, 0))
