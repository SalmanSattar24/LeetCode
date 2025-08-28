# # 680 - Valid Palindrome II
#
# Difficulty: Easy
#
# Given a string s, return true if the s can be palindrome after deleting at most
# one character from it.
#
#
# Example 1:
#
#
# Input: s = "aba" Output: true
#
#
# Example 2:
#
#
# Input: s = "abca" Output: true Explanation: You could delete the character 'c'.
#
#
# Example 3:
#
#
# Input: s = "abc" Output: false
#
#
#
# Constraints:
#
#
# 1 <= s.length <= 105 s consists of lowercase English letters.
#

class Solution:
    def validPalindrome(self, s: str) -> bool:
        """
        Check if string can become palindrome by deleting at most one character
        Time: O(n) - single pass through string
        Space: O(1) - constant extra space
        """
        def checkPalindrome(left: int, right: int) -> bool:
            """
            Helper to validate substring is palindrome
            Args:
                left: Left pointer index
                right: Right pointer index
            Returns:
                bool: True if substring is palindrome
            """
            while left < right:
                # Compare characters from both ends
                if s[left] != s[right]:
                    return False  # Found mismatch
                # Move pointers inward
                left += 1
                right -= 1
            return True  # All characters matched

        # Initialize two pointers at string ends
        left, right = 0, len(s) - 1
        
        while left < right:
            # Found character mismatch
            if s[left] != s[right]:
                # Try both possible deletions:
                # 1. Skip left character (delete left)
                # 2. Skip right character (delete right)
                return (checkPalindrome(left + 1, right) or  
                       checkPalindrome(left, right - 1))
            
            # Characters match - move pointers inward
            left += 1
            right -= 1
        
        # No deletion needed - already palindrome
        return True

# Test cases:
# "aba" -> True (already palindrome)
# "abca" -> True (delete 'c')
# "abc" -> False (needs 2 deletions)
# "deeee" -> True (delete 'd')