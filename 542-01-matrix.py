# # 542 - 01 Matrix
#
# Difficulty: Medium
#
# Given an m x n binary matrix mat, return the distance of the nearest 0 for each
# cell.
#
# The distance between two cells sharing a common edge is 1.
#
#
# Example 1:
#
#
# Input: mat = [[0,0,0],[0,1,0],[0,0,0]] Output: [[0,0,0],[0,1,0],[0,0,0]]
#
#
# Example 2:
#
#
# Input: mat = [[0,0,0],[0,1,0],[1,1,1]] Output: [[0,0,0],[0,1,0],[1,2,1]]
#
#
#
# Constraints:
#
#
# m == mat.length n == mat[i].length 1 <= m, n <= 104 1 <= m * n <= 104 mat[i][j]
# is either 0 or 1. There is at least one 0 in mat.
#
#
#
# Note: This question is the same as 1765: https://leetcode.com/problems/map-of-
# highest-peak/

class Solution:
    @staticmethod
    def print_matrix_with_indices(matrix: List[List[int]]) -> None:
        """Nicely prints a 2D matrix with row and column indices aligned."""
        if not matrix or not matrix[0]:
            print("Empty matrix!")
            return

        m, n = len(matrix), len(matrix[0])
        max_val_width = max(len(str(cell)) for row in matrix for cell in row)

        # Format column headers as c0, c1, ..., cN
        header = "      " + "".join(f"{'c'+str(col):>{max_val_width + 3}}" for col in range(n))
        print(header)

        # Format each row with label r0, r1, ..., rM
        for row in range(m):
            row_label = f"r{row:<2} →"
            values = "".join(f"{matrix[row][col]:>{max_val_width + 3}}" for col in range(n))
            print(f"{row_label} {values}")



    def updateMatrix(self, mat: List[List[int]]) -> List[List[int]]:
        # Dimensions of the matrix (rows × columns)
        m, n = len(mat), len(mat[0])
        
        # Use the maximum possible distance as the initial placeholder
        # Since the max distance any cell could have is m * n in a grid of size m × n
        DEFAULT_VAL = m * n
        
        # Create a result matrix initialized with default large values
        # Each cell will eventually hold the shortest distance to a 0
        res = [[DEFAULT_VAL] * n for _ in range(m)]

        # ---------- FIRST PASS ----------
        # Traverse from top-left to bottom-right
        for r in range(m):
            for c in range(n):
                if mat[r][c] == 0:
                    # Distance to nearest 0 is 0 for the cell itself
                    res[r][c] = 0
                else:
                    # Check top neighbor's distance if it exists
                    if r > 0:
                        res[r][c] = min(res[r][c], res[r - 1][c] + 1)
                    # Check left neighbor's distance if it exists
                    if c > 0:
                        res[r][c] = min(res[r][c], res[r][c - 1] + 1)
                    # At this point, the cell holds the best info from top/left

        # ---------- SECOND PASS ----------
        # Traverse from bottom-right to top-left
        # This helps incorporate distance info from bottom and right neighbors
        for r in reversed(range(m)):
            for c in reversed(range(n)):
                if mat[r][c] == 0:
                    # Skip cells that are already 0 — no need to update
                    continue
                # Check bottom neighbor's distance if it exists
                if r < m - 1:
                    res[r][c] = min(res[r][c], res[r + 1][c] + 1)
                # Check right neighbor's distance if it exists
                if c < n - 1:
                    res[r][c] = min(res[r][c], res[r][c + 1] + 1)
                # Cell now considers all four directions for the best minimal path

        # Final matrix with shortest distances to the nearest 0 in each cell
        return res

        
        # self.print_matrix_with_indices(mat)
        # print()
        # self.print_matrix_with_indices(res)


        return res