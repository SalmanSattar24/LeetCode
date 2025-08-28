# # 874 - Backspace String Compare
#
# Difficulty: Easy
#
# Given two strings s and t, return true if they are equal when both are typed
# into empty text editors. '#' means a backspace character.
#
# Note that after backspacing an empty text, the text will continue empty.
#
#
# Example 1:
#
#
# Input: s = "ab#c", t = "ad#c" Output: true Explanation: Both s and t become
# "ac".
#
#
# Example 2:
#
#
# Input: s = "ab##", t = "c#d#" Output: true Explanation: Both s and t become "".
#
#
# Example 3:
#
#
# Input: s = "a#c", t = "b" Output: false Explanation: s becomes "c" while t
# becomes "b".
#
#
#
# Constraints:
#
#
# 1 <= s.length, t.length <= 200 s and t only contain lowercase letters and '#'
# characters.
#
#
#
# Follow up: Can you solve it in O(n) time and O(1) space?

class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        """
        Compares two strings after applying backspace operations.

        The character '#' in the string represents a backspace that deletes the preceding
        character in the string. If there is nothing before the '#', it has no effect.

        Args:
            s (str): The first string.
            t (str): The second string.

        Returns:
            bool: True if the processed strings are equal, False otherwise.
        """

        # Initialize empty stacks to simulate the typing process for each string.
        s_stack = []
        t_stack = []

        # Get the lengths of both input strings.
        s_len, t_len = len(s), len(t)

        # Iterate up to the length of the longer string to process all characters.
        for i in range(max(s_len, t_len)):

            # Process the i-th character of the first string 's' if it exists.
            if i < s_len:
                # If the character is a backspace '#'.
                if s[i] == '#':
                    # If the stack for 's' is not empty, pop the last entered character (backspace effect).
                    if s_stack:
                        s_stack.pop()
                # If the character is not a backspace, push it onto the stack for 's'.
                else:
                    s_stack.append(s[i])

            # Process the i-th character of the second string 't' if it exists.
            if i < t_len:
                # If the character is a backspace '#'.
                if t[i] == '#':
                    # If the stack for 't' is not empty, pop the last entered character (backspace effect).
                    if t_stack:
                        t_stack.pop()
                # If the character is not a backspace, push it onto the stack for 't'.
                else:
                    t_stack.append(t[i])

        # After processing all characters of both strings, the stacks 's_stack' and 't_stack'
        # will contain the final characters of the strings after all backspace operations.
        # Join the characters in each stack to form the processed strings and compare them.
        return ''.join(s_stack) == ''.join(t_stack)