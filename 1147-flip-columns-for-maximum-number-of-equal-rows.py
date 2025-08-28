# # 1147 - Flip Columns For Maximum Number of Equal Rows
#
# Difficulty: Medium
#
# You are given an m x n binary matrix matrix.
#
# You can choose any number of columns in the matrix and flip every cell in that
# column (i.e., Change the value of the cell from 0 to 1 or vice versa).
#
# Return the maximum number of rows that have all values equal after some number
# of flips.
#
#
# Example 1:
#
#
# Input: matrix = [[0,1],[1,1]] Output: 1 Explanation: After flipping no values, 1
# row has all values equal.
#
#
# Example 2:
#
#
# Input: matrix = [[0,1],[1,0]] Output: 2 Explanation: After flipping values in
# the first column, both rows have equal values.
#
#
# Example 3:
#
#
# Input: matrix = [[0,0,0],[0,0,1],[1,1,0]] Output: 2 Explanation: After flipping
# values in the first two columns, the last two rows have equal values.
#
#
#
# Constraints:
#
#
# m == matrix.length n == matrix[i].length 1 <= m, n <= 300 matrix[i][j] is either
# 0 or 1.
#

class Solution:
    def maxEqualRowsAfterFlips(self, matrix: List[List[int]]) -> int:
        # Dictionary to store the frequency of each row pattern
        row_pattern_map = defaultdict(int)

        # Iterate over each row in the matrix
        for row in matrix:
            # Convert the row to a tuple to use it as a dictionary key
            row_key = tuple(row)

            # If the first element of the row is 1, flip the entire row
            if row[0] == 1:
                # Flip the row by changing 0 to 1 and 1 to 0
                ''' Technique #1 '''
                # Flipping each col manually with if stmt
                # row_key = tuple([0 if col == 1 else 1 for col in row])
                ''' Technique #2 '''
                # Flipping each col with bitwise XOR operation
                row_key = tuple([col ^ 1 for col in row])
                '''
                Example:
                1 0 1    0 1 0   
                0 0 1 -> 0 0 1   
                0 1 0    0 1 0 
                
                Now we can see there are 2 rows (highest frequency) 
                with the same pattern this means we can flip the 
                second column and get 2 rows where all values are same. 
                '''

            # Increment the count of this row pattern in the dictionary
            row_pattern_map[row_key] += 1

        # Return the maximum frequency of any row pattern
        return max(row_pattern_map.values())

