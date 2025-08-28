# # 402 - Remove K Digits
#
# Difficulty: Medium
#
# Given string num representing a non-negative integer num, and an integer k,
# return the smallest possible integer after removing k digits from num.
#
#
# Example 1:
#
#
# Input: num = "1432219", k = 3 Output: "1219" Explanation: Remove the three
# digits 4, 3, and 2 to form the new number 1219 which is the smallest.
#
#
# Example 2:
#
#
# Input: num = "10200", k = 1 Output: "200" Explanation: Remove the leading 1 and
# the number is 200. Note that the output must not contain leading zeroes.
#
#
# Example 3:
#
#
# Input: num = "10", k = 2 Output: "0" Explanation: Remove all the digits from the
# number and it is left with nothing which is 0.
#
#
#
# Constraints:
#
#
# 1 <= k <= num.length <= 105 num consists of only digits. num does not have any
# leading zeros except for the zero itself.
#

class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        """
        Removes k digits from the input string num to get the smallest possible number.

        Args:
            num: A string representing a non-negative integer.
            k: An integer representing the number of digits to remove.

        Returns:
            A string representing the smallest possible number after removing k digits.
            Returns "0" if all digits are removed.
        """
        stack = []  # Initialize an empty stack to store the digits of the resulting number.

        for n in num:
            # Iterate through each digit 'n' in the input string 'num'.

            while k and stack and stack[-1] > n:
                # While we still have digits to remove (k > 0) and the stack is not empty and
                # the last digit in the stack is greater than the current digit 'n':
                stack.pop()  # Remove the last digit from the stack.  This is because removing a
                                # larger digit from the left side makes the number smaller.
                k -= 1      # Decrement k since we removed a digit.

            stack.append(n)  # Append the current digit 'n' to the stack.

        # After iterating through all digits, we might still have some digits to remove (k > 0)
        # if the number was monotonically increasing or non-decreasing.
        while k:
            stack.pop()  # Remove the remaining k digits from the end of the stack.  Removing from
                           # the end has the least impact on the number's magnitude.
            k -= 1      # Decrement k.

        res = ''.join(stack).lstrip('0') or "0"  # Construct the result string from the digits in
                                                 # the stack.  lstrip('0') removes any leading zeros.
                                                 # If the result is an empty string (meaning all digits were removed),
                                                 # return "0" instead.

        return res  # Return the resulting smallest possible number as a string.
