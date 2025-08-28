# # 9 - Palindrome Number
#
# Difficulty: Easy
#
# Given an integer x, return true if x is a palindrome, and false otherwise.
#
#
# Example 1:
#
#
# Input: x = 121 Output: true Explanation: 121 reads as 121 from left to right and
# from right to left.
#
#
# Example 2:
#
#
# Input: x = -121 Output: false Explanation: From left to right, it reads -121.
# From right to left, it becomes 121-. Therefore it is not a palindrome.
#
#
# Example 3:
#
#
# Input: x = 10 Output: false Explanation: Reads 01 from right to left. Therefore
# it is not a palindrome.
#
#
#
# Constraints:
#
#
# -231 <= x <= 231 - 1
#
#
#
# Follow up: Could you solve it without converting the integer to a string?

class Solution:
    def isPalindrome(self, x: int) -> bool:
        """
        Determine if an integer is a palindrome without converting it to a string.
        Args:
            x: Integer to check
        Returns:
            bool: True if x is a palindrome, False otherwise
        """
        # Step 1: Handle edge cases
        # Negative numbers are not palindromes (e.g., -121 is not the same backward).
        # Numbers ending in 0 are not palindromes unless the number is 0 itself 
        # (e.g., 10 is not a palindrome).
        if x < 0 or (x % 10 == 0 and x != 0):
            return False
        
        # Step 2: Initialize a variable to store the reversed second half of the number
        reverted_num = 0
        
        # Step 3: Reverse the second half of the number
        # Continue until the original number (x) is less than or equal to the reversed number
        # (reverted_num).
        # This ensures we only process half of the digits.
        while x > reverted_num:
            # Extract the last digit of x and add it to reverted_num.
            # Multiply reverted_num by 10 to shift its digits to the left.
            reverted_num = (reverted_num * 10) + x % 10
            # Remove the last digit from x by performing integer division by 10.
            x //= 10
        
        # Step 4: Check if the number is a palindrome
        # A number is a palindrome if:
        # - The first half (x) is equal to the reversed second half (reverted_num), OR
        # - The first half (x) is equal to the reversed second half without its middle digit
        #   (reverted_num // 10).
        # The second condition handles cases where the number has an odd number of digits.
        return reverted_num == x or x == reverted_num // 10

# Example walkthrough:
# Input: x = 121
# Step 1: x is not negative and does not end in 0, so proceed.
# Step 2: Initialize reverted_num = 0.
# Step 3: Reverse the second half of the number:
#   Iteration 1: reverted_num = 0 * 10 + 121 % 10 = 1, x = 121 // 10 = 12
#   Iteration 2: reverted_num = 1 * 10 + 12 % 10 = 12, x = 12 // 10 = 1
# Step 4: Check if x == reverted_num or x == reverted_num // 10:
#   x = 1, reverted_num = 12, reverted_num // 10 = 1
#   x == reverted_num // 10, so return True.

# Edge cases:
# 1. Negative numbers (e.g., -121) -> False
# 2. Numbers ending in 0 but not 0 itself (e.g., 10) -> False
# 3. Single-digit numbers (e.g., 7) -> True
# 4. Palindromic numbers (e.g., 121, 1221) -> True
# 5. Non-palindromic numbers (e.g., 123) -> False

# Time complexity:
# - O(log10(n)): The loop runs approximately half the number of digits in x.
# Space complexity:
# - O(1): Only a few variables are used.