# # 2343 - Count Unguarded Cells in the Grid
#
# Difficulty: Medium
#
# You are given two integers m and n representing a 0-indexed m x n grid. You are
# also given two 2D integer arrays guards and walls where guards[i] = [rowi, coli]
# and walls[j] = [rowj, colj] represent the positions of the ith guard and jth
# wall respectively.
#
# A guard can see every cell in the four cardinal directions (north, east, south,
# or west) starting from their position unless obstructed by a wall or another
# guard. A cell is guarded if there is at least one guard that can see it.
#
# Return the number of unoccupied cells that are not guarded.
#
#
# Example 1:
#
#
# Input: m = 4, n = 6, guards = [[0,0],[1,1],[2,3]], walls = [[0,1],[2,2],[1,4]]
# Output: 7 Explanation: The guarded and unguarded cells are shown in red and
# green respectively in the above diagram. There are a total of 7 unguarded cells,
# so we return 7.
#
#
# Example 2:
#
#
# Input: m = 3, n = 3, guards = [[1,1]], walls = [[0,1],[1,0],[2,1],[1,2]] Output:
# 4 Explanation: The unguarded cells are shown in green in the above diagram.
# There are a total of 4 unguarded cells, so we return 4.
#
#
#
# Constraints:
#
#
# 1 <= m, n <= 105 2 <= m * n <= 105 1 <= guards.length, walls.length <= 5 * 104 2
# <= guards.length + walls.length <= m * n guards[i].length == walls[j].length ==
# 2 0 <= rowi, rowj < m 0 <= coli, colj < n All the positions in guards and walls
# are unique.
#

from typing import List

class Solution:
    def printTable(self, grid: List[List[int]]) -> None:
        """
        Print the grid with uniform spacing for each cell.
        """
        cell_width = 3
        for row in grid:
            print("".join(f"{str(cell):<{cell_width}}" for cell in row))

    def countUnguarded(self, m: int, n: int, guards: List[List[int]], walls: List[List[int]]) -> int:
        """
        Count the number of unguarded cells in a grid with given guards and walls.
        """
        # Initialize the grid with dimensions m x n
        grid = [[0] * n for _ in range(m)]

        # Place guards and walls on the grid
        for r, c in guards:
            grid[r][c] = 'G'
        for r, c in walls:
            grid[r][c] = 'W'

        def propagateGuard(r: int, c: int, dr: int, dc: int) -> None:
            """
            Propagate the guard's influence in the specified direction.
            """
            nr, nc = r + dr, c + dc
            while (0 <= nr < m) and (0 <= nc < n) and grid[nr][nc] not in ('G', 'W'):
                grid[nr][nc] = 1
                nr += dr
                nc += dc

        # Propagate guard influence in all four cardinal directions
        for r, c in guards:
            propagateGuard(r, c, 1, 0)  # South
            propagateGuard(r, c, -1, 0) # North
            propagateGuard(r, c, 0, 1)  # East
            propagateGuard(r, c, 0, -1) # West

        # Count the number of unguarded cells
        res = 0

        for r in range(m):
            for c in range(n):
                if grid[r][c] == 0:
                    res += 1

        # Print the grid and the result
        # self.printTable(grid)
        # print('\n res:', res)

        return res

