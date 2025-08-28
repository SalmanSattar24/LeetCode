# # 50 - Pow(x, n)
#
# Difficulty: Medium
#
# Implement pow(x, n), which calculates x raised to the power n (i.e., xn).
#
#
# Example 1:
#
#
# Input: x = 2.00000, n = 10 Output: 1024.00000
#
#
# Example 2:
#
#
# Input: x = 2.10000, n = 3 Output: 9.26100
#
#
# Example 3:
#
#
# Input: x = 2.00000, n = -2 Output: 0.25000 Explanation: 2-2 = 1/22 = 1/4 = 0.25
#
#
#
# Constraints:
#
#
# -100.0 < x < 100.0 -231 <= n <= 231-1 n is an integer. Either x is not zero or n
# > 0. -104 <= xn <= 104
#

# Implementation of power function using fast exponentiation algorithm

class Solution:
    def myPow(self, x: float, n: int) -> float:
        """
        Calculate x raised to power n using fast exponentiation
        Time: O(log n)
        Space: O(1)
        """
        def calcExp(x: float, n: int) -> float:
            """
            Helper function to calculate positive exponents
            Uses binary exponentiation technique
            """
            if n == 0:
                return 1
            
            result = 1
            
            while n != 0:
                # If power is odd:
                # Multiply result by x once and reduce n by 1 to make it even
                if n % 2 == 1:
                    result = result * x
                    n -= 1

                    """
                    All exponent values will eventually be reduced down to n=1
                    so this case will trigger at some point and that is when
                    res variable will be assigned the final answer
                    """
                
                # If power is even:
                # Square the base (x *= x) and halve the power (n //= 2)
                else:
                    x *= x
                    n //= 2

                    '''
                    This continues as long as n is even and x hold the result 
                    until n becomes 1 when that answer is assigned to res
                    '''
                    
            return result
        
        # Calculate result for absolute value of n
        result = calcExp(x, abs(n))
        
        # If n is negative, return reciprocal
        if n < 0:
            return 1 / result
        return result

# Notes:
# 1. Algorithm uses binary exponentiation:
#    - For even powers: x^n = (x^2)^(n/2)
#    - For odd powers: x^n = x * x^(n-1)

# 2. Example: x^10
#    10 = 1010 in binary
#    x^10 = x^8 * x^2
#    Reduces operations from 10 to 4

# 3. Edge cases handled:
#    - n = 0 (returns 1)
#    - n < 0 (returns reciprocal)
#    - x = 0 (returns 0 for n > 0)

# 4. Time complexity: O(log n)
#    - Power is halved in each iteration
#    - Number of iterations equals number of bits in n

# Test cases:
# x=2.0, n=10 -> 1024.0
# x=2.0, n=-2 -> 0.25
# x=2.0, n=0 -> 1.0