# # 2685 - First Completely Painted Row or Column
#
# Difficulty: Medium
#
# You are given a 0-indexed integer array arr, and an m x n integer matrix mat.
# arr and mat both contain all the integers in the range [1, m * n].
#
# Go through each index i in arr starting from index 0 and paint the cell in mat
# containing the integer arr[i].
#
# Return the smallest index i at which either a row or a column will be completely
# painted in mat.
#
#
# Example 1:
#
#
# Input: arr = [1,3,4,2], mat = [[1,4],[2,3]] Output: 2 Explanation: The moves are
# shown in order, and both the first row and second column of the matrix become
# fully painted at arr[2].
#
#
# Example 2:
#
#
# Input: arr = [2,8,7,4,1,3,5,6,9], mat = [[3,2,5],[1,4,6],[8,7,9]] Output: 3
# Explanation: The second column becomes fully painted at arr[3].
#
#
#
# Constraints:
#
#
# m == mat.length n = mat[i].length arr.length == m * n 1 <= m, n <= 105 1 <= m *
# n <= 105 1 <= arr[i], mat[r][c] <= m * n All the integers of arr are unique. All
# the integers of mat are unique.
#

from typing import List

class Solution:
    def firstCompleteIndex(self, arr: List[int], mat: List[List[int]]) -> int:
        m = len(mat)      # Number of rows in the matrix
        n = len(mat[0])   # Number of columns in the matrix

        # row_paint_tracker[i] tracks how many painted cells are in the ith row
        row_paint_tracker = [0] * m

        # col_paint_tracker[j] tracks how many painted cells are in the jth column
        col_paint_tracker = [0] * n

        # Create a mapping from value → (row, col) location in the matrix
        # This allows constant-time lookup to find where each value lives
        val_to_position = {}
        for r in range(m):
            for c in range(n):
                val_to_position[mat[r][c]] = (r, c)

        # Iterate through the painting sequence
        for i, val in enumerate(arr):
            row, col = val_to_position[val]  # Get the location of the current value

            # Paint the cell and update counters
            row_paint_tracker[row] += 1
            col_paint_tracker[col] += 1

            # \U0001f6a8 Key condition check:
            # When row_paint_tracker[row] == n:
            # → it means we've painted 'n' cells in this row — i.e., the **entire row is painted**
            #
            # Similarly, when col_paint_tracker[col] == m:
            # → it means we've painted 'm' cells in this column — i.e., the **entire column is painted**
            #
            # Since we paint one cell at a time, the first time either of these becomes true
            # corresponds to the earliest index i where a row or column is fully painted.
            if row_paint_tracker[row] == n or col_paint_tracker[col] == m:
                return i  # Return the current index — first full row or column achieved
