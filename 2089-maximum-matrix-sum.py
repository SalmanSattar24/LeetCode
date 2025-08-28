# # 2089 - Maximum Matrix Sum
#
# Difficulty: Medium
#
# You are given an n x n integer matrix. You can do the following operation any
# number of times:
#
#
# Choose any two adjacent elements of matrix and multiply each of them by -1.
#
#
# Two elements are considered adjacent if and only if they share a border.
#
# Your goal is to maximize the summation of the matrix's elements. Return the
# maximum sum of the matrix's elements using the operation mentioned above.
#
#
# Example 1:
#
#
# Input: matrix = [[1,-1],[-1,1]] Output: 4 Explanation: We can follow the
# following steps to reach sum equals 4:
# - Multiply the 2 elements in the first row by -1.
# - Multiply the 2 elements in the first column by -1.
#
#
# Example 2:
#
#
# Input: matrix = [[1,2,3],[-1,-2,-3],[1,2,3]] Output: 16 Explanation: We can
# follow the following step to reach sum equals 16:
# - Multiply the 2 last elements in the second row by -1.
#
#
#
# Constraints:
#
#
# n == matrix.length == matrix[i].length 2 <= n <= 250 -105 <= matrix[i][j] <= 105
#

class Solution:
    def maxMatrixSum(self, matrix: List[List[int]]) -> int:
        # Initialize variables
        abs_matrix_sum = 0  # Sum of absolute values of all elements in the matrix
        min_val = float('inf')  # Minimum absolute value in the matrix
        num_neg = 0  # Count of negative numbers in the matrix

        # Iterate over each element in the matrix
        for row in matrix:
            for val in row:  # Use len(matrix[0]) to handle non-square matrices

                # Add the absolute value of the current element to the sum
                abs_matrix_sum += abs(val)

                # If the current element is negative, increment the negative count
                if val < 0:
                    num_neg += 1

                # Update the minimum absolute value
                min_val = min(min_val, abs(val))

        # Debugging output to understand the intermediate values
        # print('sum: ', abs_matrix_sum, '\nmin_val: ', min_val, '\nnum_neg: ', num_neg)

        # If the number of negative elements is even, return the sum of absolute values
        if num_neg % 2 == 0:
            return abs_matrix_sum
        else:
            # If the number of negative elements is odd, subtract twice the minimum absolute value
            # Explanation:
            # - If the number of negative elements is odd, flipping all negative elements to positive
            #   will result in one negative element remaining.
            # - To maximize the sum, we need to flip one positive element to negative to balance the
            #   remaining negative element.
            # - The best candidate to flip is the element with the smallest absolute value (`min_val`),
            #   as this will minimize the reduction in the sum.
            # - Subtracting twice the minimum absolute value (`min_val * 2`) accounts for flipping
            #   this smallest element from positive to negative.
            return abs_matrix_sum - (min_val * 2)