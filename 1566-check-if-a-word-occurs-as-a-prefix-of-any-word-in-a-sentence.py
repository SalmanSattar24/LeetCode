# # 1566 - Check If a Word Occurs As a Prefix of Any Word in a Sentence
#
# Difficulty: Easy
#
# Given a sentence that consists of some words separated by a single space, and a
# searchWord, check if searchWord is a prefix of any word in sentence.
#
# Return the index of the word in sentence (1-indexed) where searchWord is a
# prefix of this word. If searchWord is a prefix of more than one word, return the
# index of the first word (minimum index). If there is no such word return -1.
#
# A prefix of a string s is any leading contiguous substring of s.
#
#
# Example 1:
#
#
# Input: sentence = "i love eating burger", searchWord = "burg" Output: 4
# Explanation: "burg" is prefix of "burger" which is the 4th word in the sentence.
#
#
# Example 2:
#
#
# Input: sentence = "this problem is an easy problem", searchWord = "pro" Output:
# 2 Explanation: "pro" is prefix of "problem" which is the 2nd and the 6th word in
# the sentence, but we return 2 as it's the minimal index.
#
#
# Example 3:
#
#
# Input: sentence = "i am tired", searchWord = "you" Output: -1 Explanation: "you"
# is not a prefix of any word in the sentence.
#
#
#
# Constraints:
#
#
# 1 <= sentence.length <= 100 1 <= searchWord.length <= 10 sentence consists of
# lowercase English letters and spaces. searchWord consists of lowercase English
# letters.
#

class Solution:
    def isPrefixOfWord(self, sentence: str, searchWord: str) -> int:
        L = len(sentence)  # Get the length of the sentence
        word_index = 1  # Initialize the 1-based index of the current word
        search_len = len(searchWord)  # Get the length of the searchWord
        start = 0  # Initialize the pointer to traverse the sentence

        while start < L:
            # Skip leading spaces to find the start of the next word
            while start < L and sentence[start] == ' ':
                start += 1
            if start >= L:
                break  # If the pointer goes out of bounds, break the loop

            # Check if the current word starts with searchWord
            i = 0  # Initialize the pointer to traverse the searchWord
            while i < search_len and start + i < L and sentence[start + i] == searchWord[i]:
                i += 1  # Compare each character of the current word with the searchWord
            if i == search_len:
                return word_index  # If all characters match, return the 1-based index of the word

            # Move to the end of the current word
            while start < L and sentence[start] != ' ':
                start += 1

            # Move to the next word
            word_index += 1

        return -1  # If no word in the sentence starts with searchWord, return -1