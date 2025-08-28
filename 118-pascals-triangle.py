# # 118 - Pascal's Triangle
#
# Difficulty: Easy
#
# Given an integer numRows, return the first numRows of Pascal's triangle.
#
# In Pascal's triangle, each number is the sum of the two numbers directly above
# it as shown:
#
#
# Example 1: Input: numRows = 5 Output: [[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]
# Example 2: Input: numRows = 1 Output: [[1]]
#
#
# Constraints:
#
#
# 1 <= numRows <= 30
#

class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        if numRows == 1:
            return [[1]]
        elif numRows == 2:
            return [[1], [1, 1]]
        
        res = [[1], [1, 1]]
        for r in range(3, numRows + 1):
            newRow = [1] * r
            for pos in range(1, r - 1):
                # calculate the new row based on the previous row
                newRow[pos] = res[-1][pos - 1] + res[-1][pos]
            res.append(newRow)

        return res