# # 305 - Number of Islands II
#
# Difficulty: Hard
#
# You are given an empty 2D binary grid grid of size m x n. The grid represents a
# map where 0's represent water and 1's represent land. Initially, all the cells
# of grid are water cells (i.e., all the cells are 0's).
#
# We may perform an add land operation which turns the water at position into a
# land. You are given an array positions where positions[i] = [ri, ci] is the
# position (ri, ci) at which we should operate the ith operation.
#
# Return an array of integers answer where answer[i] is the number of islands
# after turning the cell (ri, ci) into a land.
#
# An island is surrounded by water and is formed by connecting adjacent lands
# horizontally or vertically. You may assume all four edges of the grid are all
# surrounded by water.
#
#
# Example 1:
#
#
# Input: m = 3, n = 3, positions = [[0,0],[0,1],[1,2],[2,1]] Output: [1,1,2,3]
# Explanation: Initially, the 2d grid is filled with water.
# - Operation #1: addLand(0, 0) turns the water at grid[0][0] into a land. We have
#   1 island.
# - Operation #2: addLand(0, 1) turns the water at grid[0][1] into a land. We
#   still have 1 island.
# - Operation #3: addLand(1, 2) turns the water at grid[1][2] into a land. We have
#   2 islands.
# - Operation #4: addLand(2, 1) turns the water at grid[2][1] into a land. We have
#   3 islands.
#
#
# Example 2:
#
#
# Input: m = 1, n = 1, positions = [[0,0]] Output: [1]
#
#
#
# Constraints:
#
#
# 1 <= m, n, positions.length <= 104 1 <= m * n <= 104 positions[i].length == 2 0
# <= ri < m 0 <= ci < n
#
#
#
# Follow up: Could you solve it in time complexity O(k log(mn)), where k ==
# positions.length?

from typing import List

class Solution:
    def numIslands2(self, m: int, n: int, positions: List[List[int]]) -> List[int]:
        """
        Calculates the number of islands after each add land operation.

        Args:
            m: The number of rows in the grid.
            n: The number of columns in the grid.
            positions: A list of [row, col] pairs representing land cells being added sequentially.

        Returns:
            A list of integers where the i-th integer is the number of islands
            after processing the i-th position in the 'positions' list.
        """

        # --- Disjoint Set Union (DSU) Data Structures ---
        # parent: A list where parent[i] stores the parent of element i.
        #         Initially, all cells are water, so we mark them with -1.
        #         When a cell becomes land, parent[i] = i means it's the root of its own set.
        #         A 1D representation is used for the 2D grid: index = row * n + col.
        parent = [-1] * (m * n)

        # rank: Used for the union-by-size (or union-by-rank) optimization.
        #       Here, it will store the size of the set (number of elements in the tree)
        #       if the element is a root. Initialized to 0 for all cells.
        rank = [0] * (m * n)

        # islands: An integer counter for the current number of disjoint islands.
        islands = 0

        # --- DSU Helper Functions (Nested Functions) ---
        # These functions are defined within numIslands2 to have access to
        # 'parent', 'rank', and 'islands' variables from the enclosing scope
        # via the 'nonlocal' keyword.

        def isLand(x: int) -> bool:
            """
            Checks if the cell at 1D index 'x' is currently land.
            Land cells have a parent entry that is not -1 (water).
            """
            nonlocal parent  # Declare intent to use 'parent' from the outer scope.
            return parent[x] >= 0

        def addLand(x: int):
            """
            Converts the cell at 1D index 'x' to land if it's currently water.
            If it becomes new land, it forms a new island.
            """
            nonlocal parent, islands, rank  # Declare intent to use these from the outer scope.

            # If the cell is already land, do nothing.
            if parent[x] >= 0:
                return

            # Convert to land:
            parent[x] = x  # The new land cell is initially its own parent (root of a new set).
            rank[x] = 1    # The size of this new set (island) is 1.
            islands += 1   # Increment the total number of islands.

        def find(x: int) -> int:
            """
            Finds the representative (root) of the set containing element 'x'.
            Implements path compression (specifically, path halving) for efficiency.
            Assumes 'x' is already land and part of a set (i.e., parent[x] is not -1).
            """
            nonlocal parent  # Declare intent to use 'parent' from the outer scope.

            # Traverse up the tree until we find the root.
            # The root of a set is an element 'r' where parent[r] == r.
            while parent[x] != x:
                # Path Halving: Make 'x' point to its grandparent.
                # This shortens the path from 'x' to the root for future 'find' calls.
                parent[x] = parent[parent[x]]
                # Move 'x' to its new parent (which was its grandparent).
                x = parent[x]
            # 'x' is now the root of the set.
            return x

        def union(n1: int, n2: int):
            """
            Unites the sets containing elements 'n1' and 'n2'.
            Uses union-by-size (tracked by the 'rank' array).
            If 'n1' and 'n2' are already in the same set, does nothing.
            Otherwise, merges the two sets and decrements the island count.
            """
            nonlocal islands, rank, parent  # Declare intent to use these from the outer scope.

            # Find the roots of the sets containing n1 and n2.
            p1 = find(n1)
            p2 = find(n2)

            # If p1 and p2 are different, they are in different sets. Merge them.
            if p1 != p2:
                # Union-by-size: Attach the root of the smaller tree to the root of the larger tree.
                # 'rank' here stores the size of the tree rooted at p1 or p2.
                if rank[p1] < rank[p2]:
                    # p1's set is smaller. Make p2 the parent of p1.
                    parent[p1] = p2
                    # Add the size of p1's set to p2's set.
                    rank[p2] += rank[p1]
                else: # rank[p1] >= rank[p2]
                    # p2's set is smaller or equal. Make p1 the parent of p2.
                    parent[p2] = p1
                    # Add the size of p2's set to p1's set.
                    rank[p1] += rank[p2]

                # Since two islands have merged into one, decrement the total island count.
                islands -= 1

        # --- Main Logic ---

        # Edge case: If the grid dimensions are invalid, return an empty list.
        if m <= 0 or n <= 0:
            return []

        # res: A list to store the number of islands after each 'addLand' operation.
        res = []

        # Define relative coordinates for neighbors (Down, Up, Right, Left).
        # dr for delta row, dc for delta column.
        dr = [1, -1, 0, 0]
        dc = [0, 0, 1, -1]

        # Process each position where land is added.
        for r, c in positions:
            # Convert 2D grid coordinates (r, c) to a 1D index.
            land_linear_pos = (r * n) + c

            # Note on potential out-of-bounds for land_linear_pos if r,c are malicious:
            # This code assumes r,c from positions are within valid grid bounds [0,m-1]x[0,n-1]
            # as per typical problem constraints for LeetCode 305.
            # If land_linear_pos could be out of bounds for 'parent' or 'rank' arrays,
            # an explicit boundary check for 'land_linear_pos' itself against m*n might be needed
            # before accessing parent[land_linear_pos] or rank[land_linear_pos].
            # However, addLand has a guard `if parent[x] >= 0` which implicitly handles
            # already processed valid land. The critical part is that 'x' must be a valid index.

            # Attempt to add land at the current position.
            # If it's already land, addLand does nothing.
            # If it's new land, 'islands' count is incremented inside addLand.
            addLand(land_linear_pos)

            # After 'addLand', if 'land_linear_pos' was valid and water, it's now land.
            # If it was already land, its DSU state is unchanged by this call to addLand.
            # Now, check its 4-directional neighbors to see if we can union sets.
            for i in range(4):
                # Calculate coordinates of the current neighbor.
                neighbor_r, neighbor_c = r + dr[i], c + dc[i]

                # Convert neighbor's 2D coordinates to 1D index.
                neighbor_linear_pos = (neighbor_r * n) + neighbor_c

                # Check if the neighbor is within the grid boundaries.
                if (0 <= neighbor_r < m and
                    0 <= neighbor_c < n and
                    # And also check if this neighbor is already land.
                    isLand(neighbor_linear_pos)):
                    
                    # If the neighbor is valid and is land,
                    # try to union the current land cell's set with the neighbor's set.
                    # The 'union' function will only merge and decrement 'islands'
                    # if they belong to different sets.
                    # It's crucial that 'land_linear_pos' is confirmed to be land before unioning.
                    # 'addLand' ensures 'parent[land_linear_pos]' is set if it was new land.
                    # If 'addLand' was called on an already existing land cell, 'parent[land_linear_pos]'
                    # would already be >= 0.
                    if parent[land_linear_pos] != -1: # Ensure current cell is indeed land before union.
                                                      # This check is a safeguard; addLand should make it land.
                        union(land_linear_pos, neighbor_linear_pos)

            # After processing the current 'addLand' operation and any resulting unions,
            # append the current number of islands to the result list.
            res.append(islands)

        # Return the list containing the number of islands at each step.
        return res