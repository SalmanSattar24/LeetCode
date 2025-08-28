# # 69 - Sqrt(x)
#
# Difficulty: Easy
#
# Given a non-negative integer x, return the square root of x rounded down to the
# nearest integer. The returned integer should be non-negative as well.
#
# You must not use any built-in exponent function or operator.
#
#
# For example, do not use pow(x, 0.5) in c++ or x ** 0.5 in python.
#
#
#
# Example 1:
#
#
# Input: x = 4 Output: 2 Explanation: The square root of 4 is 2, so we return 2.
#
#
# Example 2:
#
#
# Input: x = 8 Output: 2 Explanation: The square root of 8 is 2.82842..., and
# since we round it down to the nearest integer, 2 is returned.
#
#
#
# Constraints:
#
#
# 0 <= x <= 231 - 1
#

class Solution:
    def mySqrt(self, x: int) -> int:
        # Edge case: if x is 0 or 1
        if x <= 1:
            return x
        
        # Initialize binary search boundaries
        left, right = 0, x 

        # Binary search loop
        while left <= right:  # Changed condition to include equal
            # Calculate midpoint
            # Use (left + right) // 2 to avoid overflow
            mid = (left + right) // 2

            # Found exact square root
            if mid * mid == x:
                return mid
            
            # Mid squared is too large, search left half
            elif mid * mid > x:
                right = mid - 1
            
            # Mid squared is too small, search right half
            else:
                left = mid + 1
        
        # Return floor value of square root
        return right

# Test cases:
# 4 -> 2
# 8 -> 2
# 0 -> 0
# 1 -> 1
# 2147483647 -> 46340