# # 36 - Valid Sudoku
#
# Difficulty: Medium
#
# Determine if a 9 x 9 Sudoku board is valid. Only the filled cells need to be
# validated according to the following rules:
#
#
# Each row must contain the digits 1-9 without repetition. Each column must
# contain the digits 1-9 without repetition. Each of the nine 3 x 3 sub-boxes of
# the grid must contain the digits 1-9 without repetition.
#
#
# Note:
#
#
# A Sudoku board (partially filled) could be valid but is not necessarily
# solvable. Only the filled cells need to be validated according to the mentioned
# rules.
#
#
#
# Example 1:
#
#
# Input: board = [["5","3",".",".","7",".",".",".","."]
# ,["6",".",".","1","9","5",".",".","."] ,[".","9","8",".",".",".",".","6","."]
# ,["8",".",".",".","6",".",".",".","3"] ,["4",".",".","8",".","3",".",".","1"]
# ,["7",".",".",".","2",".",".",".","6"] ,[".","6",".",".",".",".","2","8","."]
# ,[".",".",".","4","1","9",".",".","5"] ,[".",".",".",".","8",".",".","7","9"]]
# Output: true
#
#
# Example 2:
#
#
# Input: board = [["8","3",".",".","7",".",".",".","."]
# ,["6",".",".","1","9","5",".",".","."] ,[".","9","8",".",".",".",".","6","."]
# ,["8",".",".",".","6",".",".",".","3"] ,["4",".",".","8",".","3",".",".","1"]
# ,["7",".",".",".","2",".",".",".","6"] ,[".","6",".",".",".",".","2","8","."]
# ,[".",".",".","4","1","9",".",".","5"] ,[".",".",".",".","8",".",".","7","9"]]
# Output: false Explanation: Same as Example 1, except with the 5 in the top left
# corner being modified to 8. Since there are two 8's in the top left 3x3 sub-box,
# it is invalid.
#
#
#
# Constraints:
#
#
# board.length == 9 board[i].length == 9 board[i][j] is a digit 1-9 or '.'.
#

from typing import List

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        """
        Determines if a 9x9 Sudoku board is valid.
        - Each row, column, and 3x3 sub-box must contain unique digits (1-9).
        - Empty cells (".") are ignored.
        
        Approach:
        - Use sets to track seen numbers in rows, columns, and sub-boxes.
        - Iterate through the board and check for duplicates before adding numbers to sets.
        
        Complexity:
        - Time Complexity: O(81) ≈ O(1), since the board size is fixed.
        - Space Complexity: O(81) ≈ O(1), due to storing numbers in sets.
        """

        # Initialize sets for rows, columns, and sub-boxes
        row_set = [set() for _ in range(9)]  # Tracks numbers in each row
        col_set = [set() for _ in range(9)]  # Tracks numbers in each column
        box_set = {(i, j): set() for i in range(3) for j in range(3)}  # Tracks numbers in each 3x3 sub-box

        # Iterate through the board
        for r in range(9):  # Loop through rows
            for c in range(9):  # Loop through columns
                num = board[r][c]  # Get the current cell value
                
                if num == ".":  # Skip empty cells
                    continue
                
                """
                Explanation of box_index calculation:
                - The Sudoku board consists of 9 sub-boxes, each 3x3 in size.
                - To determine which sub-box a cell belongs to, we divide its row and column indices by 3.
                - This effectively groups rows into sets of three:
                  - Rows 0-2 → 0, Rows 3-5 → 1, Rows 6-8 → 2
                - Similarly, columns are grouped into sets of three:
                  - Columns 0-2 → 0, Columns 3-5 → 1, Columns 6-8 → 2
                - Using (r // 3, c // 3) ensures correct indexing in the dictionary.
                """
                # Calculate the correct box index using (r // 3, c // 3)
                box_index = (r // 3, c // 3)

                # Check for duplicates in row, column, or sub-box
                if(
                    num in row_set[r] or
                    num in col_set[c] or
                    num in box_set[box_index]
                ):
                    return False  # If duplicate found, board is invalid
                
                # Add number to respective sets
                row_set[r].add(num)  # Add to row tracking set
                col_set[c].add(num)  # Add to column tracking set
                box_set[box_index].add(num)  # Add to sub-box tracking set

        return True  # If no duplicates found, board is valid


        """
        3x3 Sub-boxes in Sudoku
        A standard 9x9 Sudoku board is divided into nine 3x3 sub-boxes. 
        These sub-boxes are indexed from 0 to 8, starting from the top-left sub-box and moving left to right, 
        top to bottom. Here's a visual representation of the sub-box indices:

        0 0 0 | 1 1 1 | 2 2 2      
        0 0 0 | 1 1 1 | 2 2 2
        0 0 0 | 1 1 1 | 2 2 2
        ---------------------
        3 3 3 | 4 4 4 | 5 5 5
        3 3 3 | 4 4 4 | 5 5 5
        3 3 3 | 4 4 4 | 5 5 5
        ---------------------
        6 6 6 | 7 7 7 | 8 8 8
        6 6 6 | 7 7 7 | 8 8 8
        6 6 6 | 7 7 7 | 8 8 8

        Index Calculation
        To determine which 3x3 sub-box a cell (r, c) belongs to, we can use integer division 
        (also known as floor division) to group the rows and columns into sets of three.

        Row Grouping:

        r // 3 gives the row group index.
        For example:
        Rows 0, 1, 2 belong to row group 0.
        Rows 3, 4, 5 belong to row group 1.
        Rows 6, 7, 8 belong to row group 2.
        Column Grouping:

        c // 3 gives the column group index.
        For example:
        Columns 0, 1, 2 belong to column group 0.
        Columns 3, 4, 5 belong to column group 1.
        Columns 6, 7, 8 belong to column group 2.
        Combining Row and Column Groups:

        To get a unique index for each 3x3 sub-box, we combine the row and column group indices.
        The formula (r // 3) * 3 + (c // 3) achieves this by:
        Multiplying the row group index by 3 to account for the three column groups within each row group.
        Adding the column group index to get the final sub-box index.

        Example 1:

        5 3 . | . 7 . | . . .
        6 . . | 1 9 5 | . . .
        . 9 8 | . . . | . 6 .
        ---------------------
        8 . . | . 6 . | . . 3
        4 . . | 8 . 3 | . . 1
        7 . . | . 2 . | . . 6
        ---------------------
        . 6 . | . . . | 2 8 .
        . . . | 4 1 9 | . . 5
        . . . | . 8 . | . 7 9

        As we iterate through the board, we will update the rows, cols, 
        and boxes sets with the digits we encounter.

        For example, when we encounter the digit 5 at position (0, 0):
        We add 5 to rows[0] (the set for the first row).
        We add 5 to cols[0] (the set for the first column).
        We add 5 to boxes[0] (the set for the top-left 3x3 sub-box).
        
        By the end of the iteration, these sets will help us ensure that 
        there are no duplicate digits in any row, column, or sub-box.
        """