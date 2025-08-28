# # 342 - Power of Four
#
# Difficulty: Easy
#
# Given an integer n, return true if it is a power of four. Otherwise, return
# false.
#
# An integer n is a power of four, if there exists an integer x such that n == 4x.
#
#
# Example 1: Input: n = 16 Output: true Example 2: Input: n = 5 Output: false
# Example 3: Input: n = 1 Output: true
#
#
# Constraints:
#
#
# -231 <= n <= 231 - 1
#
#
#
# Follow up: Could you solve it without loops/recursion?

from math import log10

class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        """
        Checks if a given integer n is a power of four.

        Args:
            n: The integer to check.

        Returns:
            True if n is a power of four, False otherwise.
        """
        
        # Base case: If n is not positive, it cannot be a power of four
        if n <= 0:
            return False
        
        # Calculate the logarithm of n with base 4 using the change of base formula
        # log_b(a) = log_c(a) / log_c(b)
        # Here, base 10 logarithms (log10) are used for convenience.
        x = (log10(n) / log10(4))

        # Check if the logarithm is an integer. 
        # If x is an integer, then n is a power of four.
        # For example, if n = 16, x will be 2.0 which is an integer (16 = 4^2).
        if x % 1 == 0:

            return True
        
        # If the logarithm is not an integer, then n is not a power of four.
        return False
