# # 130 - Surrounded Regions
#
# Difficulty: Medium
#
# You are given an m x n matrix board containing letters 'X' and 'O', capture
# regions that are surrounded:
#
#
# Connect: A cell is connected to adjacent cells horizontally or vertically.
# Region: To form a region connect every 'O' cell. Surround: The region is
# surrounded with 'X' cells if you can connect the region with 'X' cells and none
# of the region cells are on the edge of the board.
#
#
# To capture a surrounded region, replace all 'O's with 'X's in-place within the
# original board. You do not need to return anything.
#
#
# Example 1:
#
#
# Input: board =
# [["X","X","X","X"],["X","O","O","X"],["X","X","O","X"],["X","O","X","X"]]
#
# Output:
# [["X","X","X","X"],["X","X","X","X"],["X","X","X","X"],["X","O","X","X"]]
#
# Explanation:
#
# In the above diagram, the bottom region is not captured because it is on the
# edge of the board and cannot be surrounded.
#
#
# Example 2:
#
#
# Input: board = [["X"]]
#
# Output: [["X"]]
#
#
#
# Constraints:
#
#
# m == board.length n == board[i].length 1 <= m, n <= 200 board[i][j] is 'X' or
# 'O'.
#

class Solution:
    def solve(self, board: List[List[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        
        ROWS, COLS = len(board), len(board[0])

        def dfs(r, c):

            # if out of bound or not 'O', return
            if (
                r < 0 or r == ROWS or
                c < 0 or c == COLS or 
                board[r][c] != 'O'
            ):
                return
                        
            # mark this as S (saved)
            board[r][c] = 'S'
            
            dfs(r + 1, c)
            dfs(r - 1, c)        
            dfs(r, c + 1)
            dfs(r, c - 1)

        for r in range(ROWS):
            for c in range(COLS):
                if (
                    (
                        r == 0 or c == 0 or
                        r == ROWS - 1 or c == COLS - 1 
                    ) and board[r][c] == 'O'
                ):
                    dfs(r, c)
        

        for r in range(ROWS):
            for c in range(COLS):
                # if saved change to X
                if board[r][c] == 'S':
                    board[r][c] = 'O'
                # if not saved capture
                elif board[r][c] == 'O':
                    board[r][c] = 'X'