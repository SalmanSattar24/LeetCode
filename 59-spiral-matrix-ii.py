# # 59 - Spiral Matrix II
#
# Difficulty: Medium
#
# Given a positive integer n, generate an n x n matrix filled with elements from 1
# to n2 in spiral order.
#
#
# Example 1:
#
#
# Input: n = 3 Output: [[1,2,3],[8,9,4],[7,6,5]]
#
#
# Example 2:
#
#
# Input: n = 1 Output: [[1]]
#
#
#
# Constraints:
#
#
# 1 <= n <= 20
#

class Solution:
    def generateMatrix(self, n: int) -> List[List[int]]:
        
        top, bottom = 0, n - 1
        left, right = 0, n - 1

        res = [[0] * n for _ in range(n)]

        val = 1
        while left <= right:

            # fill top row
            for c in range(left, right + 1):
                res[top][c] = val
                val += 1
            top += 1

            # fill right col
            for r in range(top, bottom + 1):
                res[r][right] = val
                val += 1
            right -= 1

            # fill the bottom row
            for c in range(right, left - 1, -1):
                res[bottom][c] = val
                val += 1
            bottom -= 1

            # fill the left col
            for r in range(bottom, top - 1, -1):
                res[r][left] = val
                val += 1
            left += 1
        
        return res