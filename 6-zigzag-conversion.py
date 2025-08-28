# # 6 - Zigzag Conversion
#
# Difficulty: Medium
#
# The string "PAYPALISHIRING" is written in a zigzag pattern on a given number of
# rows like this: (you may want to display this pattern in a fixed font for better
# legibility)
#
#
# P   A   H   N A P L S I I G Y   I   R
#
#
# And then read line by line: "PAHNAPLSIIGYIR"
#
# Write the code that will take a string and make this conversion given a number
# of rows:
#
#
# string convert(string s, int numRows);
#
#
#
# Example 1:
#
#
# Input: s = "PAYPALISHIRING", numRows = 3 Output: "PAHNAPLSIIGYIR"
#
#
# Example 2:
#
#
# Input: s = "PAYPALISHIRING", numRows = 4 Output: "PINALSIGYAHRPI" Explanation: P
# I    N A   L S  I G Y A   H R P     I
#
#
# Example 3:
#
#
# Input: s = "A", numRows = 1 Output: "A"
#
#
#
# Constraints:
#
#
# 1 <= s.length <= 1000 s consists of English letters (lower-case and upper-case),
# ',' and '.'. 1 <= numRows <= 1000
#

class Solution:
    def convert(self, s: str, numRows: int) -> str:
        """
        Converts a string into a zigzag pattern based on a specified number of rows.

        Args:
            s: The input string to be converted.
            numRows: The number of rows to use for the zigzag pattern.

        Returns:
            The converted string, arranged in the zigzag pattern.
        """
        
        # Handle the edge case: If numRows is 1 or greater than or equal to the length of the string,
        # the string is already in a single row.
        if numRows <= 1 or numRows >= len(s):
            return s

        # Initialize an empty list of strings to represent the rows of the zigzag pattern.
        rows = ["" for _ in range(numRows)]
        # Initialize row_index to 0, as we start from the first row.
        row_index = 0
        # Initialize step to 1, meaning we initially move downwards through rows.
        step = 1

        # Iterate through each character of the input string
        for char in s:
            # Append the current character to the string at the current row index.
            rows[row_index] += char
            # Move to the next row by adding step to the row_index
            row_index += step

            # Check if the last row has been reached:
            if row_index == numRows - 1:
                # If the last row is reached, change the step to -1 to move upwards.
                step = -1
            
            # Check if the first row has been reached:
            elif row_index == 0:
                # If the first row is reached, change the step to 1 to move downwards.
                step = 1
        
        # Finally, join the strings of all the rows together to form the final zigzag string.
        return ''.join(rows)
