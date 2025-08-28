# # 524 - Longest Word in Dictionary through Deleting
#
# Difficulty: Medium
#
# Given a string s and a string array dictionary, return the longest string in the
# dictionary that can be formed by deleting some of the given string characters.
# If there is more than one possible result, return the longest word with the
# smallest lexicographical order. If there is no possible result, return the empty
# string.
#
#
# Example 1:
#
#
# Input: s = "abpcplea", dictionary = ["ale","apple","monkey","plea"] Output:
# "apple"
#
#
# Example 2:
#
#
# Input: s = "abpcplea", dictionary = ["a","b","c"] Output: "a"
#
#
#
# Constraints:
#
#
# 1 <= s.length <= 1000 1 <= dictionary.length <= 1000 1 <= dictionary[i].length
# <= 1000 s and dictionary[i] consist of lowercase English letters.
#

from typing import List

class Solution:
    def findLongestWord(self, s: str, dictionary: List[str]) -> str:
        """
        Finds the longest word in the given dictionary that is a subsequence of the given string s.
        If there are multiple such words, it returns the lexicographically smallest one.

        Args:
            s (str): The main string to check against.
            dictionary (List[str]): A list of words to search within.

        Returns:
            str: The longest word from the dictionary that is a subsequence of s.
                 If multiple such words exist, returns the lexicographically smallest one.
                 Returns an empty string if no such word is found.
        """

        # Get the length of the main string s for efficient access in the helper function.
        len_s = len(s)

        def checkValidSubstring(word: str) -> bool:
            """
            Checks if a given 'word' is a subsequence of the main string 's'.

            A word is a subsequence of s if it can be formed by deleting some (or none)
            of the characters of s without disturbing the relative order of the remaining characters.

            Args:
                word (str): The word to check if it's a subsequence of s.

            Returns:
                bool: True if 'word' is a subsequence of 's', False otherwise.
            """
            # Initialize pointers for the current character in 'word' (i) and 's' (j).
            i, j = 0, 0
            # Get the length of the 'word' for efficient access.
            len_word = len(word)

            # Iterate while we haven't reached the end of both the 'word' and the main string 's'.
            while i < len_word and j < len_s:
                # If the current characters in 'word' and 's' match.
                if word[i] == s[j]:
                    # If this is the last character of the 'word', it means we have found
                    # all characters of 'word' in 's' in the correct order, so it's a subsequence.
                    if i == len_word - 1:
                        return True
                    # If it's not the last character, move to the next character in 'word'.
                    i += 1
                    j += 1
                # If the characters don't match, move to the next character in 's' to look for a match.
                else:
                    j += 1

            # If the loop finishes and we haven't returned True, it means we haven't found all
            # characters of 'word' in 's' in the correct order.
            return False

        # Initialize variables to keep track of the length of the longest valid word found so far
        # and the longest valid word itself.
        len_longest = 0
        res = ''

        # Iterate through each word in the given 'dictionary'.
        # The commented-out line shows an alternative approach to sort the dictionary first
        # by length (descending) and then lexicographically (ascending). This could potentially
        # optimize the search by finding longer and lexicographically smaller words earlier.
        # However, the current approach iterates through the dictionary as is.
        # for w in sorted(dictionary, key = lambda x: (-len(x), x)):
        for w in dictionary:
            # Check if the current word 'w' is a valid subsequence of 's'.
            if checkValidSubstring(w):
                # If 'w' is a valid subsequence and its length is greater than the length
                # of the current longest word found ('len_longest').
                if len(w) > len_longest:
                    # Update the longest word found ('res') to the current word 'w'.
                    res = w
                    # Update the length of the longest word found.
                    len_longest = len(w)
                # If 'w' is a valid subsequence and its length is equal to the length
                # of the current longest word found. In this case, we need to choose the
                # lexicographically smaller word.
                elif len(w) == len_longest and w < res:
                    # Update the longest word found ('res') to the current word 'w'
                    # because it's lexicographically smaller.
                    res = w

        # After checking all the words in the dictionary, 'res' will hold the longest
        # word that is a subsequence of 's', and in case of ties in length, the
        # lexicographically smallest one.
        return res