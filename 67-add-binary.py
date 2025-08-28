# # 67 - Add Binary
#
# Difficulty: Easy
#
# Given two binary strings a and b, return their sum as a binary string.
#
#
# Example 1: Input: a = "11", b = "1" Output: "100" Example 2: Input: a = "1010",
# b = "1011" Output: "10101"
#
#
# Constraints:
#
#
# 1 <= a.length, b.length <= 104 a and b consist only of '0' or '1' characters.
# Each string does not contain leading zeros except for the zero itself.
#

class Solution:
    def addBinary(self, a: str, b: str) -> str:
        # Convert binary strings to integers (base 2)
        a_ans = int(a, 2)    # First number
        b_carry = int(b, 2)  # Second number (will be used for carry)
        
        # Continue while there's a carry
        while b_carry:
            # XOR gives sum without carry
            # e.g., 1^1=0, 1^0=1, 0^0=0
            answer = a_ans ^ b_carry
            
            # AND with left shift gives carry
            # e.g., (1&1)<<1 = 10, (1&0)<<1 = 0
            carry = (a_ans & b_carry) << 1
            
            # Update values for next iteration
            a_ans = answer     # Current sum becomes first number
            b_carry = carry    # Current carry becomes second number
        
        # Convert result to binary string
        # bin() adds '0b' prefix, so slice it off with [2:]
        return bin(a_ans)[2:]

# Test cases:
# "11" + "1" = "100"     # 3 + 1 = 4
# "1010" + "1011" = "10101"   # 10 + 11 = 21
# "0" + "0" = "0"       # 0 + 0 = 0