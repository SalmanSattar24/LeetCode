# # 227 - Basic Calculator II
#
# Difficulty: Medium
#
# Given a string s which represents an expression, evaluate this expression and
# return its value.
#
# The integer division should truncate toward zero.
#
# You may assume that the given expression is always valid. All intermediate
# results will be in the range of [-231, 231 - 1].
#
# Note: You are not allowed to use any built-in function which evaluates strings
# as mathematical expressions, such as eval().
#
#
# Example 1: Input: s = "3+2*2" Output: 7 Example 2: Input: s = " 3/2 " Output: 1
# Example 3: Input: s = " 3+5 / 2 " Output: 5
#
#
# Constraints:
#
#
# 1 <= s.length <= 3 * 105 s consists of integers and operators ('+', '-', '*',
# '/') separated by some number of spaces. s represents a valid expression. All
# the integers in the expression are non-negative integers in the range [0, 231 -
# 1]. The answer is guaranteed to fit in a 32-bit integer.
#

import re

class Solution:
    def calculate(self, s: str) -> int:
        # Split the string into tokens (numbers and operators)
        tokens = [x for x in re.split(r'([*/+\-])', s) if x.strip()]
        
        # First pass: handle multiplication and division
        stack = []
        i = 0
        while i < len(tokens):
            if tokens[i] in ['*', '/']:
                # Perform multiplication or division with the previous number
                num1 = stack.pop()
                num2 = int(tokens[i + 1])
                if tokens[i] == '*':
                    stack.append(num1 * num2)
                else:
                    stack.append(int(num1 / num2))  # Ensure integer division
                i += 2  # Move past the operator and the next number
            else:
                if tokens[i] in ['+', '-']:
                    stack.append(tokens[i])  # Append operator
                else:
                    stack.append(int(tokens[i]))  # Append number as integer
                i += 1
        
        # Second pass: handle addition and subtraction
        result = stack[0]
        i = 1
        while i < len(stack):
            if stack[i] == '+':
                result += stack[i + 1]
            elif stack[i] == '-':
                result -= stack[i + 1]
            i += 2  # Move to the next operator
        
        return result

# Example usage:
# s = "3+2*2"
# solution = Solution()
# print(solution.calculate(s))  # Output: 7