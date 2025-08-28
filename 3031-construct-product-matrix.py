# # 3031 - Construct Product Matrix
#
# Difficulty: Medium
#
# Given a 0-indexed 2D integer matrix grid of size n * m, we define a 0-indexed 2D
# matrix p of size n * m as the product matrix of grid if the following condition
# is met:
#
#
# Each element p[i][j] is calculated as the product of all elements in grid except
# for the element grid[i][j]. This product is then taken modulo 12345.
#
#
# Return the product matrix of grid.
#
#
# Example 1:
#
#
# Input: grid = [[1,2],[3,4]] Output: [[24,12],[8,6]] Explanation: p[0][0] =
# grid[0][1] * grid[1][0] * grid[1][1] = 2 * 3 * 4 = 24 p[0][1] = grid[0][0] *
# grid[1][0] * grid[1][1] = 1 * 3 * 4 = 12 p[1][0] = grid[0][0] * grid[0][1] *
# grid[1][1] = 1 * 2 * 4 = 8 p[1][1] = grid[0][0] * grid[0][1] * grid[1][0] = 1 *
# 2 * 3 = 6 So the answer is [[24,12],[8,6]].
#
# Example 2:
#
#
# Input: grid = [[12345],[2],[1]] Output: [[2],[0],[0]] Explanation: p[0][0] =
# grid[0][1] * grid[0][2] = 2 * 1 = 2. p[0][1] = grid[0][0] * grid[0][2] = 12345 *
# 1 = 12345. 12345 % 12345 = 0. So p[0][1] = 0. p[0][2] = grid[0][0] * grid[0][1]
# = 12345 * 2 = 24690. 24690 % 12345 = 0. So p[0][2] = 0. So the answer is
# [[2],[0],[0]].
#
#
# Constraints:
#
#
# 1 <= n == grid.length <= 105 1 <= m == grid[i].length <= 105 2 <= n * m <= 105 1
# <= grid[i][j] <= 109
#

# Import the List type from the typing module for type hinting, which improves code clarity.
from typing import List

class Solution:
  """
  A class that contains the logic to solve the product matrix problem.
  """
  def constructProductMatrix(self, grid: List[List[int]]) -> List[List[int]]:
    """
    Constructs a new matrix 'p' from an input matrix 'grid'. Each element 
    p[i][j] is the product of all elements in the original 'grid' except 
    for the element grid[i][j] itself. All calculations are performed 
    modulo 12345 to handle potentially large product values.

    The algorithm cleverly avoids division (which is complex in modular arithmetic)
    and a naive O(N^2 * M^2) approach. Instead, it uses a two-pass strategy
    that runs in efficient O(N*M) time. It treats the 2D grid as if it were a 
    single, flattened list.

    - The first pass calculates the "prefix product" for each cell: the product
      of all elements that come *before* it in a top-to-bottom, left-to-right traversal.
    - The second pass calculates the "postfix product": the product of all elements
      that come *after* it, and multiplies this by the stored prefix product.

    The combination of prefix and postfix products for a cell gives the total product
    of all other elements in the grid.
    """

    # --- Initialization ---

    # Get the dimensions of the input grid: N rows and M columns.
    # It's assumed the grid is non-empty.
    N, M = len(grid), len(grid[0])
    
    # Initialize the result matrix, 'res'. It has the same dimensions as the grid.
    # We start every cell with a value of 1 because 1 is the multiplicative identity.
    # Any number multiplied by 1 is itself, making it a safe starting point for our products.
    res = [[1] * M for _ in range(N)]
    
    # Define the modulus value. All multiplications will be performed modulo this number
    # to keep the results within a specific range and prevent integer overflow issues.
    MOD = 12345

    # --- Pass 1: Prefix Product Calculation (Top-to-Bottom, Left-to-Right) ---

    # 'prefix_product' will accumulate the product of all elements we have visited so far.
    # It starts at 1, the multiplicative identity.
    prefix_product = 1
    
    # Iterate through the grid from the top-left corner (0,0) to the bottom-right (N-1, M-1).
    for row in range(N):
      for col in range(M):
        # For the current cell (row, col), the product of all elements *before* it
        # is the current value of 'prefix_product'.
        # We multiply the current value in res[row][col] (which is initially 1)
        # by this prefix product. We also apply the modulo to keep the number small.
        res[row][col] = (res[row][col] * prefix_product) % MOD
        
        # After using the current prefix_product, we update it for the *next* iteration.
        # We multiply it by the value of the current grid cell, grid[row][col].
        # This updated value will then be the correct prefix product for the next cell in the traversal.
        prefix_product = (prefix_product * grid[row][col]) % MOD
            

    # --- Pass 2: Postfix Product Calculation (Bottom-to-Top, Right-to-Left) ---

    # 'postfix_product' will accumulate the product of all elements starting from the end of the grid.
    # It also starts at 1.
    postfix_product = 1
    
    # Iterate through the grid in reverse order, from the bottom-right corner (N-1, M-1)
    # back to the top-left (0,0).
    for row in reversed(range(N)):
      for col in reversed(range(M)):
        # At this point, res[row][col] holds the prefix product.
        # We now multiply it by the 'postfix_product', which is the product of all elements
        # that come *after* the current cell.
        # The result is (prefix product) * (postfix product), which is exactly the
        # product of all elements except the one at grid[row][col].
        # The modulo is applied to get the final correct value for this cell.
        res[row][col] = (res[row][col] * postfix_product) % MOD
        
        # Similar to the first pass, we update the 'postfix_product' for the next iteration
        # (in reverse) by multiplying it by the current cell's value.
        postfix_product = (postfix_product * grid[row][col]) % MOD

    # --- Finalization ---

    # After both passes are complete, the 'res' matrix contains the final calculated values.
    # Return the completed result matrix.
    return res