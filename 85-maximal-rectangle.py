# # 85 - Maximal Rectangle
#
# Difficulty: Hard
#
# Given a rows x cols binary matrix filled with 0's and 1's, find the largest
# rectangle containing only 1's and return its area.
#
#
# Example 1:
#
#
# Input: matrix = [["1","0","1","0","0"],["1","0","1","1","1"],["1","1","1","1","1
# "],["1","0","0","1","0"]] Output: 6 Explanation: The maximal rectangle is shown
# in the above picture.
#
#
# Example 2:
#
#
# Input: matrix = [["0"]] Output: 0
#
#
# Example 3:
#
#
# Input: matrix = [["1"]] Output: 1
#
#
#
# Constraints:
#
#
# rows == matrix.length cols == matrix[i].length 1 <= row, cols <= 200
# matrix[i][j] is '0' or '1'.
#

class Solution:
    def maximalRectangle(self, matrix: List[List[str]]) -> int:
        # Get the number of rows and columns in the matrix
        ROWS, COLS = len(matrix), len(matrix[0])

        # Initialize the histogram to store the heights of the histogram
        histogram = [0] * COLS

        # Initialize the variable to store the maximum area
        max_area = 0

        # Iterate over each row in the matrix
        for r in range(ROWS):
            # Update the histogram based on the current row
            for c in range(COLS):
                if matrix[r][c] == '1':
                    histogram[c] += 1
                else:
                    histogram[c] = 0

            # Print the histogram
            # print(histogram)

            # Initialize an empty stack to store (index, height) pairs
            stack = []  # (index, height)

            # Iterate over each bar in the histogram
            for i, h in enumerate(histogram):
                # Initialize the start index for the current bar
                start = i

                # While the stack is not empty and the current height is less than the height of the bar at the top of the stack
                while stack and stack[-1][1] > h:
                    # Pop the top element from the stack
                    index, height = stack.pop()

                    # Calculate the area with the popped height as the smallest (or minimum height) bar
                    max_area = max(max_area, (i - index) * height)

                    # Update the start index to the index of the popped element
                    start = index

                # Push the current bar (start index, height) onto the stack
                stack.append((start, h))

            # Process the remaining bars in the stack
            for i, h in stack:
                # Calculate the area with the remaining heights in the stack
                max_area = max(max_area, (len(histogram) - i) * h)

        # Return the maximum area found
        return max_area


"""
The reason we don't create the entire histogram at once and then calculate the max area is 
that the histogram needs to be updated dynamically for each row in the matrix. 
Each row in the matrix can change the heights of the columns, so we need to update the 
histogram row by row and calculate the maximum rectangle area for each updated histogram.

Detailed Explanation
Dynamic Histogram Update:

The histogram represents the heights of the columns up to the current row.
As we move to the next row, the heights of the columns can change based on whether 
the current cell is '1' or '0'.
Therefore, we need to update the histogram dynamically for each row.
Calculate Max Area for Each Updated Histogram:

After updating the histogram for each row, we calculate the maximum rectangle area for the current histogram.
This ensures that we consider the heights of the columns up to the current row when calculating the 
maximum rectangle area.
Example to Illustrate the Need for Dynamic Update
Consider the following matrix:

[
    ["1", "0", "1", "0", "0"],
    ["1", "0", "1", "1", "1"],
    ["1", "1", "1", "1", "1"],
    ["1", "0", "0", "1", "0"]
]

First Row:

Histogram: [1, 0, 1, 0, 0]
Max Area: 1
Second Row:

Histogram: [2, 0, 2, 1, 1]
Max Area: 3
Third Row:

Histogram: [3, 1, 3, 2, 2]
Max Area: 6
Fourth Row:

Histogram: [4, 0, 0, 3, 0]
Max Area: 6
As you can see, the histogram changes dynamically for each row, 
and we need to calculate the max area for each updated histogram.
"""
