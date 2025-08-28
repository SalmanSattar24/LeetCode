# # 1894 - Merge Strings Alternately
#
# Difficulty: Easy
#
# You are given two strings word1 and word2. Merge the strings by adding letters
# in alternating order, starting with word1. If a string is longer than the other,
# append the additional letters onto the end of the merged string.
#
#
#
# Return the merged string.
#
#
#
#
#
# Example 1:
#
#
#
#
#
# Input: word1 = "abc", word2 = "pqr"
#
# Output: "apbqcr"
#
# Explanation: The merged string will be merged as so:
#
# word1:  a   b   c
#
# word2:    p   q   r
#
# merged: a p b q c r
#
#
#
#
#
# Example 2:
#
#
#
#
#
# Input: word1 = "ab", word2 = "pqrs"
#
# Output: "apbqrs"
#
# Explanation: Notice that as word2 is longer, "rs" is appended to the end.
#
# word1:  a   b
#
# word2:    p   q   r   s
#
# merged: a p b q   r   s
#
#
#
#
#
# Example 3:
#
#
#
#
#
# Input: word1 = "abcd", word2 = "pq"
#
# Output: "apbqcd"
#
# Explanation: Notice that as word1 is longer, "cd" is appended to the end.
#
# word1:  a   b   c   d
#
# word2:    p   q
#
# merged: a p b q c   d
#
#
#
#
#
#
#
# Constraints:
#
#
#
#
#
# 1 <= word1.length, word2.length <= 100
#
# word1 and word2 consist of lowercase English letters.
#
#

class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        # Handle edge cases where one of the input strings is empty
        if not word1:
            return word2
        elif not word2:
            return word1
        
        # Initialize pointers for tracking position in each string
        head1 = 0  # Pointer for word1
        head2 = 0  # Pointer for word2
        L1, L2 = len(word1), len(word2)  # Get lengths of both strings
        
        # Initialize result string
        res = []
        
        # Main loop - continue while we haven't reached the end of either string
        while head1 < L1 or head2 < L2:
            # Add character from word1 if we haven't reached its end
            if head1 < L1:
                res.append(word1[head1])  # Append current char from word1
                head1 += 1           # Move pointer in word1 forward
            
            # Add character from word2 if we haven't reached its end
            if head2 < L2:
                res.append(word2[head2])  # Append current char from word2
                head2 += 1           # Move pointer in word2 forward
        
        # Handle remaining characters after main merging is done
        # if L1 == L2:
        #     return res              # If strings were same length, we're done
        # elif L1 > L2:
        #     return res + word1[head1:]  # Append remaining chars from word1
        # else:
        #     return res + word2[head2:]  # Append remaining chars from word2

        return ''.join(res)