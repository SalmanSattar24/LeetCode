# # 2231 - Find First Palindromic String in the Array
#
# Difficulty: Easy
#
# Given an array of strings words, return the first palindromic string in the
# array. If there is no such string, return an empty string "".
#
# A string is palindromic if it reads the same forward and backward.
#
#
# Example 1:
#
#
# Input: words = ["abc","car","ada","racecar","cool"] Output: "ada" Explanation:
# The first string that is palindromic is "ada". Note that "racecar" is also
# palindromic, but it is not the first.
#
#
# Example 2:
#
#
# Input: words = ["notapalindrome","racecar"] Output: "racecar" Explanation: The
# first and only string that is palindromic is "racecar".
#
#
# Example 3:
#
#
# Input: words = ["def","ghi"] Output: "" Explanation: There are no palindromic
# strings, so the empty string is returned.
#
#
#
# Constraints:
#
#
# 1 <= words.length <= 100 1 <= words[i].length <= 100 words[i] consists only of
# lowercase English letters.
#

class Solution:
    def firstPalindrome(self, words: List[str]) -> str:
        # Define a helper function that checks if a given string is a palindrome
        def isPalindrome(string: str) -> bool:
            # Initialize two pointers at the beginning and end of the string
            left, right = 0, len(string) - 1

            # Loop until the two pointers meet or cross
            while left < right:
                # If mismatch is found at current positions, the string is not a palindrome
                if string[left] != string[right]:
                    return False
                # Move both pointers inward for the next comparison
                left += 1
                right -= 1

            # If loop completes with all characters matching, it's a palindrome
            return True

        # Iterate through each word in the input array
        for word in words:
            # Check if the current word is a palindrome using the helper function
            if isPalindrome(word):
                # As soon as a palindromic string is found, return it immediately
                return word

        # If no palindrome is found after checking all words, return an empty string
        return ''
