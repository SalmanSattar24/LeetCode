# # 54 - Spiral Matrix
#
# Difficulty: Medium
#
# Given an m x n matrix, return all elements of the matrix in spiral order.
#
#
# Example 1:
#
#
# Input: matrix = [[1,2,3],[4,5,6],[7,8,9]] Output: [1,2,3,6,9,8,7,4,5]
#
#
# Example 2:
#
#
# Input: matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]] Output:
# [1,2,3,4,8,12,11,10,9,5,6,7]
#
#
#
# Constraints:
#
#
# m == matrix.length n == matrix[i].length 1 <= m, n <= 10 -100 <= matrix[i][j] <=
# 100
#

class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        result = []
        top, bottom = 0, len(matrix)
        left, right = 0, len(matrix[0])

        while left < right and top < bottom:
            
            # get every item in the top row ->
            for c in range(left, right):
                result.append(matrix[top][c])
            top += 1

            # get every item in the right col 
            for r in range(top, bottom):
                result.append(matrix[r][right - 1])
            right -= 1

            # check if there are any items left in matrix
            if not (left < right and top < bottom):
                break
            
            # get every item in the bottom row <-
            for c in range(right - 1, left - 1, -1):
                result.append(matrix[bottom - 1][c])
            bottom -= 1

            # get every item in the left col
            for r in range(bottom - 1, top - 1, -1):
                result.append(matrix[r][left])
            left += 1
        
        return result

        """
        [
            [1, 2, 3, 4]
            [5, 6, 7, 8]
            [9,10,11,12]
         ]
        """