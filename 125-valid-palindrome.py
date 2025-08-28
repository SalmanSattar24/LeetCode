# # 125 - Valid Palindrome
#
# Difficulty: Easy
#
# A phrase is a palindrome if, after converting all uppercase letters into
# lowercase letters and removing all non-alphanumeric characters, it reads the
# same forward and backward. Alphanumeric characters include letters and numbers.
#
# Given a string s, return true if it is a palindrome, or false otherwise.
#
#
# Example 1:
#
#
# Input: s = "A man, a plan, a canal: Panama" Output: true Explanation:
# "amanaplanacanalpanama" is a palindrome.
#
#
# Example 2:
#
#
# Input: s = "race a car" Output: false Explanation: "raceacar" is not a
# palindrome.
#
#
# Example 3:
#
#
# Input: s = " " Output: true Explanation: s is an empty string "" after removing
# non-alphanumeric characters. Since an empty string reads the same forward and
# backward, it is a palindrome.
#
#
#
# Constraints:
#
#
# 1 <= s.length <= 2 * 105 s consists only of printable ASCII characters.
#

class Solution:
    def isPalindrome(self, s: str) -> bool:
        # Convert entire input string to lowercase to ensure case-insensitive comparison
        s = s.lower()

        # Initialize two pointers: one starting from the beginning, the other from the end
        left, right = 0, len(s) - 1

        # Helper function to determine if a character is alphanumeric (a-z or 0-9)
        def validAlphsNum(char):
            # Return True if the character is a digit or a lowercase letter
            return ('0' <= char <= '9') or ('a' <= char <= 'z')

        # Main loop: continue checking while pointers have not crossed
        while left < right:
            # Move left pointer forward if current character is non-alphanumeric
            if not validAlphsNum(s[left]):
                left += 1
                continue

            # Move right pointer backward if current character is non-alphanumeric
            if not validAlphsNum(s[right]):
                right -= 1
                continue

            # At this point, both characters are alphanumeric — compare them
            if s[left] != s[right]:
                # If mismatch is found, it's not a palindrome
                return False

            # Move both pointers inward for the next comparison
            left += 1
            right -= 1

        # If loop completes without mismatches, the string is a valid palindrome
        return True
