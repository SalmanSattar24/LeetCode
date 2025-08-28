# # 498 - Diagonal Traverse
#
# Difficulty: Medium
#
# Given an m x n matrix mat, return an array of all the elements of the array in a
# diagonal order.
#
#
# Example 1:
#
#
# Input: mat = [[1,2,3],[4,5,6],[7,8,9]] Output: [1,2,4,7,5,3,6,8,9]
#
#
# Example 2:
#
#
# Input: mat = [[1,2],[3,4]] Output: [1,2,3,4]
#
#
#
# Constraints:
#
#
# m == mat.length n == mat[i].length 1 <= m, n <= 104 1 <= m * n <= 104 -105 <=
# mat[i][j] <= 105
#

class Solution:
    def findDiagonalOrder(self, mat: List[List[int]]) -> List[int]:
        rows = len(mat)
        cols = len(mat[0])
        going_up = True
        res = []
        x, y = 0, 0

        while len(res) != rows * cols:
            # add the current element to results
            res.append(mat[x][y])

            if going_up:
                # reached top row but more cols left
                if x == 0 and y != cols - 1:
                    y += 1 # go right
                    going_up = False
                # reached right-most col but more rows left
                elif y == cols - 1:
                    x += 1 # go down
                    going_up = False
                # more elements available diagonally up
                else:
                    # go diagonally up
                    x -= 1
                    y += 1
                
            else:
                # reached left-most col but more rows left
                if y == 0 and x != rows - 1:
                    x += 1 # go down
                    going_up = True
                # reached bottom row but more more cols MIGHT be left
                elif x == rows - 1:
                    '''
                    Even if we are at the last element here and
                    the index goes out of bound in the next line,
                    the loop stops.
                    '''
                    y += 1 # go right
                    going_up = True
                # more elements available diagonally down
                else:
                    # go diagonally down
                    x += 1
                    y -= 1
        
        return res