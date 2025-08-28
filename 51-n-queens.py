# # 51 - N-Queens
#
# Difficulty: Hard
#
# The n-queens puzzle is the problem of placing n queens on an n x n chessboard
# such that no two queens attack each other.
#
# Given an integer n, return all distinct solutions to the n-queens puzzle. You
# may return the answer in any order.
#
# Each solution contains a distinct board configuration of the n-queens'
# placement, where 'Q' and '.' both indicate a queen and an empty space,
# respectively.
#
#
# Example 1:
#
#
# Input: n = 4 Output:
# [[".Q..","...Q","Q...","..Q."],["..Q.","Q...","...Q",".Q.."]] Explanation: There
# exist two distinct solutions to the 4-queens puzzle as shown above
#
#
# Example 2:
#
#
# Input: n = 1 Output: [["Q"]]
#
#
#
# Constraints:
#
#
# 1 <= n <= 9
#

# Import List for type hinting, making the function signature clearer.
from typing import List

class Solution:
    # Define the main method that will be called to solve the N-Queens problem.
    def solveNQueens(self, n: int) -> List[List[str]]:
        """
        Solves the N-Queens puzzle for a given board size 'n'.

        The N-Queens puzzle is the problem of placing N chess queens on an N×N
        chessboard such that no two queens threaten each other. This means
        no two queens can be on the same row, column, or diagonal.

        Args:
            n: An integer representing the size of the chessboard (n x n)
               and the number of queens to place.

        Returns:
            A list of lists of strings. Each inner list represents a distinct
            solution to the N-Queens puzzle. Each string in the inner list
            represents a row of the chessboard, with 'Q' denoting a queen
            and '.' denoting an empty square.
        """

        # --- Board Representation ---
        # Initialize an n x n board with all cells set to '.' (empty).
        # This 'board' variable will be modified during the backtracking process.
        # It's a list of lists, where each inner list is a row of characters.
        # For example, if n=4, board will be:
        # [['.', '.', '.', '.'],
        #  ['.', '.', '.', '.'],
        #  ['.', '.', '.', '.'],
        #  ['.', '.', '.', '.']]
        board = [['.'] * n for _ in range(n)]

        # --- Storing Solutions ---
        # 'res' (short for results) will accumulate all valid board configurations (solutions) found.
        # Each solution will be a list of strings, representing the board.
        res = []

        # --- Tracking Attacked Positions (Optimization) ---
        # To efficiently check if a position (row, col) is under attack,
        # we use sets to keep track of occupied columns and diagonals.
        # Checking for membership in a set is an O(1) average time complexity operation.

        # 'cols_set': Stores the indices of columns that currently contain a queen.
        # If we try to place a queen in a column index that's already in this set,
        # it means that column is already attacked.
        cols_set = set()

        # 'diag_set': Stores identifiers for the main diagonals (top-left to bottom-right)
        # that are currently occupied by a queen.
        # For any cell (r, c) on a main diagonal, the value of (r - c) is constant.
        # This constant value is used as the identifier for that diagonal.
        # Example for n=4:
        # (0,0) -> 0-0=0
        # (1,1) -> 1-1=0  (Same diagonal as (0,0))
        # (0,1) -> 0-1=-1
        # (1,2) -> 1-2=-1 (Same diagonal as (0,1))
        diag_set = set()

        # 'anti_diag_set': Stores identifiers for the anti-diagonals (top-right to bottom-left)
        # that are currently occupied by a queen.
        # For any cell (r, c) on an anti-diagonal, the value of (r + c) is constant.
        # This constant value is used as the identifier for that anti-diagonal.
        # Example for n=4:
        # (0,3) -> 0+3=3
        # (1,2) -> 1+2=3  (Same anti-diagonal as (0,3))
        # (2,0) -> 2+0=2
        # (1,1) -> 1+1=2  (Same anti-diagonal as (2,0))
        anti_diag_set = set()

        # --- Backtracking Helper Function ---
        # This nested function implements the core backtracking logic.
        # It tries to place queens row by row.
        def backtrack(row: int):
            """
            Recursively attempts to place queens on the board, starting from the given 'row'.

            Args:
                row: The current row index (0-indexed) on which to try placing a queen.
            """

            # --- Base Case: All Queens Placed ---
            # If the 'row' index reaches 'n', it means we have successfully placed
            # a queen in every row from 0 to n-1 without any conflicts.
            # This signifies that a complete and valid solution has been found.
            if row == n:
                # A solution is found! Now, format it for the results.
                # Create a deep copy of the current state of the 'board'.
                # Each row in the 'board' (which is a list of characters like ['Q', '.', '.'])
                # is converted into a string (e.g., "Q..").
                board_copy = [''.join(r) for r in board] # 'r' here is a row list from 'board'
                # Add this formatted solution (list of strings) to the 'res' list.
                res.append(board_copy)
                # Terminate this path of recursion as a solution is complete.
                return

            # --- Recursive Step: Try Placing a Queen in the Current Row ---
            # Iterate through each column 'col' in the current 'row'.
            # For each column, we will attempt to place a queen.
            for col in range(n): # 'col' will go from 0 to n-1

                # Calculate the identifiers for the main diagonal and anti-diagonal
                # that the current cell (row, col) belongs to.
                diag = row - col      # Main diagonal identifier
                anti_diag = row + col # Anti-diagonal identifier

                # --- Conflict Detection ---
                # Check if placing a queen at board[row][col] is safe.
                # It's unsafe if:
                #   1. The column 'col' is already in 'cols_set' (attacked vertically).
                #   2. The main diagonal 'diag' is already in 'diag_set' (attacked diagonally).
                #   3. The anti-diagonal 'anti_diag' is already in 'anti_diag_set' (attacked anti-diagonally).
                # Note: We don't need to check for row conflicts because the 'backtrack' function
                # inherently places only one queen per row by design (it processes 'row + 1' next).
                if (col in cols_set or
                    diag in diag_set or
                    anti_diag in anti_diag_set):
                    # If any of these conditions are true, placing a queen here is not allowed.
                    # So, we 'continue' to the next column in the current row.
                    continue

                # --- Make a Choice: Place the Queen ---
                # If the current position (row, col) is safe, we place a queen there.
                board[row][col] = 'Q'
                # Update the sets to mark this column and these diagonals as occupied.
                cols_set.add(col)
                diag_set.add(diag)
                anti_diag_set.add(anti_diag)

                # --- Explore: Recurse to the Next Row ---
                # Now that a queen is placed in the current 'row',
                # recursively call 'backtrack' to try placing a queen in the next row.
                backtrack(row + 1)

                # --- Undo the Choice (Backtrack) ---
                # This part is crucial for backtracking. It's executed after the recursive
                # call `backtrack(row + 1)` returns. This means we have explored all
                # possibilities stemming from placing a queen at `board[row][col]`.
                # To explore other possibilities for the current `row` (i.e., placing
                # the queen in a different column of this `row`, or if no solution was found
                # down this path), we must revert the changes made.

                # Remove the queen from the current position, setting it back to empty.
                board[row][col] = '.'
                # Unmark the column and diagonals as occupied by removing them from the sets.
                # This makes them available for future placements in this backtracking path.
                cols_set.remove(col)
                diag_set.remove(diag)
                anti_diag_set.remove(anti_diag)

        # --- Initial Call to Start the Process ---
        # Begin the backtracking algorithm by trying to place a queen in the first row (row 0).
        backtrack(0)

        # --- Return All Found Solutions ---
        # After the initial 'backtrack(0)' call completes, 'res' will contain
        # all the distinct solutions to the N-Queens puzzle.
        return res

