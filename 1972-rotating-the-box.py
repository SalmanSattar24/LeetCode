# # 1972 - Rotating the Box
#
# Difficulty: Medium
#
# You are given an m x n matrix of characters boxGrid representing a side-view of
# a box. Each cell of the box is one of the following:
#
#
# A stone '#' A stationary obstacle '*' Empty '.'
#
#
# The box is rotated 90 degrees clockwise, causing some of the stones to fall due
# to gravity. Each stone falls down until it lands on an obstacle, another stone,
# or the bottom of the box. Gravity does not affect the obstacles' positions, and
# the inertia from the box's rotation does not affect the stones' horizontal
# positions.
#
# It is guaranteed that each stone in boxGrid rests on an obstacle, another stone,
# or the bottom of the box.
#
# Return an n x m matrix representing the box after the rotation described above.
#
#
# Example 1:
#
#
#
#
# Input: boxGrid = [["#",".","#"]] Output: [["."], ["#"], ["#"]]
#
#
# Example 2:
#
#
#
#
# Input: boxGrid = [["#",".","*","."], ["#","#","*","."]] Output: [["#","."],
# ["#","#"], ["*","*"], [".","."]]
#
#
# Example 3:
#
#
#
#
# Input: boxGrid = [["#","#","*",".","*","."], ["#","#","#","*",".","."],
# ["#","#","#",".","#","."]] Output: [[".","#","#"], [".","#","#"], ["#","#","*"],
# ["#","*","."], ["#",".","*"], ["#",".","."]]
#
#
#
# Constraints:
#
#
# m == boxGrid.length n == boxGrid[i].length 1 <= m, n <= 500 boxGrid[i][j] is
# either '#', '*', or '.'.
#

class Solution:
    def printTable(self, grid: List[List[str]]) -> None:
        # Determine the width of each cell for uniform spacing
        cell_width = 3
        for row in grid:
            # Print each cell with fixed width
            print("".join(f"{str(cell):<{cell_width}}" for cell in row))

    def rotateTheBox(self, box: List[List[str]]) -> List[List[str]]:
        ROWS, COLS = len(box), len(box[0])

        # Move stones to the right efficiently
        for r in range(ROWS):
            # Start from the rightmost column
            next_free = COLS - 1

            for c in range(COLS - 1, -1, -1):
                if box[r][c] == '#':
                    # Move the stone to the next free position
                    box[r][c] = '.'
                    box[r][next_free] = '#'
                    next_free -= 1
                
                elif box[r][c] == '*':
                    # Reset the next free position to the column just before the obstacle
                    next_free = c - 1


        # Rotate the box 90 degrees clockwise
        res = [['0'] * ROWS for _ in range(COLS)]
        for r in range(ROWS):
            for c in range(COLS):
                res[c][ROWS - 1 - r] = box[r][c]

        return res

