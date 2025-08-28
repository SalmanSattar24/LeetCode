# # 221 - Maximal Square
#
# Difficulty: Medium
#
# Given an m x n binary matrix filled with 0's and 1's, find the largest square
# containing only 1's and return its area.
#
#
# Example 1:
#
#
# Input: matrix = [["1","0","1","0","0"],["1","0","1","1","1"],["1","1","1","1","1
# "],["1","0","0","1","0"]] Output: 4
#
#
# Example 2:
#
#
# Input: matrix = [["0","1"],["1","0"]] Output: 1
#
#
# Example 3:
#
#
# Input: matrix = [["0"]] Output: 0
#
#
#
# Constraints:
#
#
# m == matrix.length n == matrix[i].length 1 <= m, n <= 300 matrix[i][j] is '0' or
# '1'.
#

class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        cache = [[0] * (len(matrix[0]) + 1) for _ in range(len(matrix) + 1)]
        top, bottom = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1
        res = 0

        for row in range(bottom, -1, -1):
            for col in range(right, - 1, -1):
                if matrix[row][col] == '1':
                    cache[row][col] = 1 + min(cache[row + 1][col], cache[row][col + 1], cache[row + 1][col + 1])
                    res = max(res, cache[row][col])
        
        return res ** 2