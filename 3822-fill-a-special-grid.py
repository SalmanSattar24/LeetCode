# # 3822 - Fill a Special Grid
#
# Difficulty: Medium
#
# You are given a non-negative integer n representing a 2n x 2n grid. You must
# fill the grid with integers from 0 to 22n - 1 to make it special. A grid is
# special if it satisfies all the following conditions:
#
#
# All numbers in the top-right quadrant are smaller than those in the bottom-right
# quadrant. All numbers in the bottom-right quadrant are smaller than those in the
# bottom-left quadrant. All numbers in the bottom-left quadrant are smaller than
# those in the top-left quadrant. Each of its quadrants is also a special grid.
#
#
# Return the special 2n x 2n grid.
#
# Note: Any 1x1 grid is special.
#
#
# Example 1:
#
#
# Input: n = 0
#
# Output: [[0]]
#
# Explanation:
#
# The only number that can be placed is 0, and there is only one possible position
# in the grid.
#
#
# Example 2:
#
#
# Input: n = 1
#
# Output: [[3,0],[2,1]]
#
# Explanation:
#
# The numbers in each quadrant are:
#
#
# Top-right: 0 Bottom-right: 1 Bottom-left: 2 Top-left: 3
#
#
# Since 0 < 1 < 2 < 3, this satisfies the given constraints.
#
#
# Example 3:
#
#
# Input: n = 2
#
# Output: [[15,12,3,0],[14,13,2,1],[11,8,7,4],[10,9,6,5]]
#
# Explanation:
#
#
#
# The numbers in each quadrant are:
#
#
# Top-right: 3, 0, 2, 1 Bottom-right: 7, 4, 6, 5 Bottom-left: 11, 8, 10, 9 Top-
# left: 15, 12, 14, 13 max(3, 0, 2, 1) < min(7, 4, 6, 5) max(7, 4, 6, 5) < min(11,
# 8, 10, 9) max(11, 8, 10, 9) < min(15, 12, 14, 13)
#
#
# This satisfies the first three requirements. Additionally, each quadrant is also
# a special grid. Thus, this is a special grid.
#
#
#
# Constraints:
#
#
# 0 <= n <= 10
#

from typing import List

class Solution:
    def specialGrid(self, n: int) -> List[List[int]]:
        """
        Generates a special 2^n x 2^n grid.

        Args:
            n: The exponent determining the grid size (2^n x 2^n).

        Returns:
            A 2D list (List[List[int]]) representing the special grid.

        Notes:
            -   The "special grid" has a specific ordering of numbers in its quadrants.
            -   This implementation uses a recursive approach to fill the grid.
            -   The 'counter' variable is crucial for assigning the correct sequence of numbers.
            -   The order of recursive calls in 'fillGrid' determines the special ordering.
        """
        side_len = 2 ** n  # Calculate the side length of the square grid (2^n).

        # Initialize the grid with zeros.  This creates a 2D list
        # where all elements are initially 0.  The grid will be populated
        # with the special sequence of numbers by the fillGrid function.
        grid = [[0] * side_len for _ in range(side_len)]

        counter = 0  # Initialize a counter to keep track of the next number to assign.
        # 'nonlocal' is used in the nested function to modify this counter.

        def fillGrid(x: int, y: int, length: int) -> None:
            """
            Recursively fills the grid with numbers.

            Args:
                x: The starting x-coordinate of the current square to fill.
                y: The starting y-coordinate of the current square to fill.
                length: The side length of the current square to fill.

            Notes:
                -   This function recursively divides the grid into quadrants.
                -   The 'counter' variable is incremented as numbers are assigned.
                -   The order of recursive calls is *critical* for the special grid property.
            """

            nonlocal counter  # Declare that we want to modify the 'counter'
            # defined in the outer scope (Solution.specialGrid).

            if length == 1:  # Base case: If the square is 1x1, fill it with the current counter value.
                grid[x][y] = counter
                counter += 1  # Increment the counter after assigning a number.
                return  # Stop the recursion for this 1x1 square.

            half_len = length // 2  # Calculate the side length of each quadrant.

            # Recursive calls to fill the four quadrants in the specific order:
            # Top-Right, Bottom-Right, Bottom-Left, Top-Left.
            # The order of these calls determines the special grid pattern.
            fillGrid(x, y, half_len)  # Top-Right quadrant
            fillGrid(x + half_len, y, half_len)  # Bottom-Right quadrant
            fillGrid(x + half_len, y - half_len, half_len)  # Bottom-Left quadrant
            fillGrid(x, y - half_len, half_len)  # Top-Left quadrant

        # Start the recursive filling process from the top-right corner
        # of the entire grid.  The initial call sets up the process
        # to fill the entire 2^n x 2^n grid.
        fillGrid(0, side_len - 1, side_len)

        return grid  # Return the filled special grid.
