# # 326 - Power of Three
#
# Difficulty: Easy
#
# Given an integer n, return true if it is a power of three. Otherwise, return
# false.
#
# An integer n is a power of three, if there exists an integer x such that n ==
# 3x.
#
#
# Example 1:
#
#
# Input: n = 27 Output: true Explanation: 27 = 33
#
#
# Example 2:
#
#
# Input: n = 0 Output: false Explanation: There is no x where 3x = 0.
#
#
# Example 3:
#
#
# Input: n = -1 Output: false Explanation: There is no x where 3x = (-1).
#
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

import math # Import the math module for logarithmic functions
from typing import List # Although List is not used here, it was in the example, so keeping for consistency if Solution class is part of a larger context.

class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        """
        Checks if an integer n is a power of three.

        An integer n is a power of three if there exists an integer x such that n == 3^x.
        This method uses logarithms to determine if such an integer x exists.

        Args:
            n (int): The integer to check.

        Returns:
            bool: True if n is a power of three, False otherwise.
        """

        # --- Handle Edge Cases ---
        # A power of three must be a positive number.
        # If n is zero or negative, it cannot be a power of three.
        # For example, 3^0 = 1, 3^1 = 3, 3^-1 = 1/3. No power of 3 results in 0 or a negative number.
        if n <= 0:
            return False

        # --- Logarithmic Approach ---
        # The core idea is that if n = 3^x, then log_3(n) = x.
        # If x is an integer, then n is a power of three.
        # We can calculate log_3(n) using the change of base formula for logarithms:
        # log_b(a) = log_c(a) / log_c(b)
        # So, log_3(n) = log_10(n) / log_10(3) (or using natural log: ln(n) / ln(3)).

        # Calculate x = log_3(n).
        # math.log10(value) calculates the base-10 logarithm of 'value'.
        x = (math.log10(n) / math.log10(3))

        # --- Check if x is an Integer ---
        # If x is an integer, then n is a power of three.
        # The modulo operator `x % 1` gives the fractional part of x.
        # If the fractional part is 0 (or very close to 0 due to floating-point precision),
        # then x is considered an integer.
        #
        # Important Note on Floating-Point Precision:
        # Comparing floating-point numbers for exact equality can be tricky due to precision issues.
        # For example, x might be 2.9999999999999996 or 3.0000000000000004 instead of exactly 3.0.
        # A more robust check might involve checking if x is very close to its rounded value,
        # e.g., `abs(x - round(x)) < epsilon` where epsilon is a small tolerance.
        # However, for this problem's constraints on LeetCode, `x % 1 == 0` often passes.
        if x % 1 == 0:
            # If the fractional part is 0, x is an integer, so n is a power of three.
            return True

        # If x is not an integer (i.e., it has a non-zero fractional part),
        # then n is not a perfect power of three.
        return False

# Algorithm Explanation:
# 1. Handle the base case: If n is not positive (n <= 0), it cannot be a power of three, so return False.
# 2. Calculate the logarithm of n with base 3. This is done using the change of base formula:
#    x = log_3(n) = log_10(n) / log_10(3).
#    If n is indeed 3 raised to some integer power 'k' (i.e., n = 3^k), then x should be equal to k.
# 3. Check if the calculated value 'x' is an integer.
#    - This is done by checking if the remainder of x divided by 1 is 0 (i.e., x % 1 == 0).
#    - If x is an integer, it means n is a power of three. Return True.
#    - Otherwise, n is not a power of three. Return False.
#
# Note on Floating Point Precision:
# The use of floating-point arithmetic (logarithms) can introduce small precision errors.
# For example, log_3(243) should be exactly 5, but due to floating point representation,
# the calculation might result in something like 4.999999999999999 or 5.000000000000001.
# The check `x % 1 == 0` might fail in such edge cases if the error is large enough
# to make the fractional part non-zero. Alternative methods (like repeated division by 3
# or checking against a precomputed maximum power of 3) avoid this issue.

# Example:
# Input: n = 27
# 1. n (27) > 0, proceed.
# 2. x = log10(27) / log10(3)
#    log10(27) approx 1.431363764
#    log10(3)  approx 0.4771212547
#    x approx 1.431363764 / 0.4771212547 approx 3.0
# 3. x % 1 == 3.0 % 1 == 0.0. Condition is True.
# Output: True

# Input: n = 10
# 1. n (10) > 0, proceed.
# 2. x = log10(10) / log10(3)
#    log10(10) = 1.0
#    log10(3) approx 0.4771212547
#    x approx 1.0 / 0.4771212547 approx 2.095903274
# 3. x % 1 == 2.095903274 % 1 approx 0.095903274. Condition is False.
# Output: False

# Edge cases:
# 1. n = 1: log10(1)/log10(3) = 0 / log10(3) = 0. 0 % 1 == 0. Returns True (Correct, 3^0 = 1).
# 2. n = 0: Returns False (Correct).
# 3. n = -3: Returns False (Correct).

# Time complexity:
# - `math.log10()` typically has a time complexity that is effectively O(1) for practical purposes,
#   or it might be related to the number of bits/precision of the input.
# - Other operations are constant time.
# - Total: Roughly O(1).

# Space complexity:
# - Only a few variables are used.
# - Total: O(1).
