# # 1400 - Find Winner on a Tic Tac Toe Game
#
# Difficulty: Easy
#
# Tic-tac-toe is played by two players A and B on a 3 x 3 grid. The rules of Tic-
# Tac-Toe are:
#
#
# Players take turns placing characters into empty squares ' '. The first player A
# always places 'X' characters, while the second player B always places 'O'
# characters. 'X' and 'O' characters are always placed into empty squares, never
# on filled ones. The game ends when there are three of the same (non-empty)
# character filling any row, column, or diagonal. The game also ends if all
# squares are non-empty. No more moves can be played if the game is over.
#
#
# Given a 2D integer array moves where moves[i] = [rowi, coli] indicates that the
# ith move will be played on grid[rowi][coli]. return the winner of the game if it
# exists (A or B). In case the game ends in a draw return "Draw". If there are
# still movements to play return "Pending".
#
# You can assume that moves is valid (i.e., it follows the rules of Tic-Tac-Toe),
# the grid is initially empty, and A will play first.
#
#
# Example 1:
#
#
# Input: moves = [[0,0],[2,0],[1,1],[2,1],[2,2]] Output: "A" Explanation: A wins,
# they always play first.
#
#
# Example 2:
#
#
# Input: moves = [[0,0],[1,1],[0,1],[0,2],[1,0],[2,0]] Output: "B" Explanation: B
# wins.
#
#
# Example 3:
#
#
# Input: moves = [[0,0],[1,1],[2,0],[1,0],[1,2],[2,1],[0,1],[0,2],[2,2]] Output:
# "Draw" Explanation: The game ends in a draw since there are no moves to make.
#
#
#
# Constraints:
#
#
# 1 <= moves.length <= 9 moves[i].length == 2 0 <= rowi, coli <= 2 There are no
# repeated elements on moves. moves follow the rules of tic tac toe.
#

class Solution:
    def tictactoe(self, moves: List[List[int]]) -> str:
        """
        Determine winner of Tic-tac-toe game from sequence of moves.
        Uses sum tracking approach where:
        - Player A moves = +1
        - Player B moves = -1
        
        Args:
            moves: List of [row, col] coordinates of moves in order
            
        Returns:
            'A' if player A wins
            'B' if player B wins
            'Draw' if game complete with no winner
            'Pending' if game incomplete
        """
        n = 3  # Board size
        
        # Track current player (+1 for A, -1 for B)
        player = 1
        
        # Arrays to track sums for each row and column
        row_res = [0] * n  # Sum of each row
        col_res = [0] * n  # Sum of each column
        diag = 0       # Sum of main diagonal (top-left to bottom-right)
        anti_diag = 0  # Sum of anti-diagonal (top-right to bottom-left)
        
        # Process each move
        for row, col in moves:
            # Update row and column sums
            row_res[row] += player
            col_res[col] += player
            
            # Update diagonal if move is on it
            if row == col:  # Main diagonal
                diag += player
            
            # Update anti-diagonal if move is on it
            if row + col == n - 1:  # Anti-diagonal
                anti_diag += player
            
            # Check for winner:
            # If any line sums to ±3, current player wins
            if any(abs(line) == n for line in (row_res[row], col_res[col], diag, anti_diag)):
                return 'A' if player == 1 else 'B'
            
            # Switch players: 1 → -1 or -1 → 1
            player *= -1
        
        # No winner: either Draw (board full) or Pending
        return 'Draw' if len(moves) == n * n else 'Pending'

"""
Example walkthrough:
moves = [[0,0], [2,0], [1,1], [2,1], [2,2]]

1. [0,0] A: row_res[0]=1, col_res[0]=1, diag=1
2. [2,0] B: row_res[2]=-1, col_res[0]=0
3. [1,1] A: row_res[1]=1, col_res[1]=1, diag=2
4. [2,1] B: row_res[2]=-2, col_res[1]=-1
5. [2,2] A: row_res[2]=-1, col_res[2]=1, diag=3 -> A wins
"""