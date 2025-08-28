# # 139 - Word Break
#
# Difficulty: Medium
#
# Given a string s and a dictionary of strings wordDict, return true if s can be
# segmented into a space-separated sequence of one or more dictionary words.
#
# Note that the same word in the dictionary may be reused multiple times in the
# segmentation.
#
#
# Example 1:
#
#
# Input: s = "leetcode", wordDict = ["leet","code"] Output: true Explanation:
# Return true because "leetcode" can be segmented as "leet code".
#
#
# Example 2:
#
#
# Input: s = "applepenapple", wordDict = ["apple","pen"] Output: true Explanation:
# Return true because "applepenapple" can be segmented as "apple pen apple". Note
# that you are allowed to reuse a dictionary word.
#
#
# Example 3:
#
#
# Input: s = "catsandog", wordDict = ["cats","dog","sand","and","cat"] Output:
# false
#
#
#
# Constraints:
#
#
# 1 <= s.length <= 300 1 <= wordDict.length <= 1000 1 <= wordDict[i].length <= 20
# s and wordDict[i] consist of only lowercase English letters. All the strings of
# wordDict are unique.
#

from typing import List

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        """
        Determines if a string 's' can be segmented into a space-separated
        sequence of one or more dictionary words.

        This solution uses dynamic programming (bottom-up approach).

        Args:
            s (str): The input string to be segmented.
            wordDict (List[str]): A list of strings representing the dictionary of words.
                                  It's often beneficial to convert wordDict to a set
                                  for faster lookups, though this solution iterates through it.

        Returns:
            bool: True if 's' can be segmented into words from wordDict, False otherwise.
        """

        # --- Dynamic Programming Table Initialization ---
        # 'dp' is a boolean array where dp[i] will be True if the suffix of 's'
        # starting at index i (i.e., s[i:]) can be segmented into words from wordDict.
        # The size of the dp array is len(s) + 1.
        # dp[len(s)] corresponds to an empty suffix string.
        dp = [False] * (len(s) + 1)

        # --- Base Case ---
        # An empty string can always be segmented (it requires no words).
        # So, dp[len(s)] (representing the state after processing the entire string 's',
        # or an empty suffix) is True.
        dp[len(s)] = True

        # --- Dynamic Programming Calculation (Bottom-Up) ---
        # Iterate backwards through the string 's', from the second to last character
        # down to the first character (index 0).
        # 'i' represents the starting index of the suffix s[i:] that we are currently
        # trying to determine if it can be segmented.
        for i in range(len(s) - 1, -1, -1):
            # For each starting position 'i', try every word 'w' in the wordDict.
            for w in wordDict:
                # Check if the current word 'w' can be a prefix of the suffix s[i:].
                # Condition 1: (i + len(w)) <= len(s)
                #   This ensures that the word 'w', if placed starting at index 'i',
                #   does not extend beyond the bounds of the string 's'.
                # Condition 2: s[i : i + len(w)] == w
                #   This checks if the substring of 's' starting at 'i' with length len(w)
                #   is actually equal to the current dictionary word 'w'.
                if (i + len(w)) <= len(s) and s[i : i + len(w)] == w:
                    # If both conditions are met, it means 'w' is a valid prefix for s[i:].
                    # Now, if 'w' is a valid prefix, the problem reduces to whether the
                    # *remaining* suffix (i.e., s[i + len(w):]) can also be segmented.
                    # The answer to this subproblem is stored in dp[i + len(w)].
                    # So, if dp[i + len(w)] is True, then s[i:] can be segmented.
                    dp[i] = dp[i + len(w)]

                # Optimization: If we have already found that dp[i] can be True
                # (meaning s[i:] can be segmented using some word from wordDict),
                # there's no need to check other words in wordDict for this starting position 'i'.
                # We can break out of the inner loop (over `wordDict`).
                if dp[i] == True:
                    break
            # If after checking all words in wordDict, dp[i] is still False,
            # it means the suffix s[i:] cannot be segmented starting with any dictionary word.

        # --- Result ---
        # The final answer is stored in dp[0].
        # dp[0] is True if the entire string s (i.e., s[0:]) can be segmented,
        # and False otherwise.
        return dp[0]

# Algorithm Explanation (Dynamic Programming - Bottom-Up):
# 1. Initialization:
#    - Create a boolean DP array `dp` of size `len(s) + 1`.
#    - `dp[i]` will be `True` if the suffix `s[i:]` can be segmented, `False` otherwise.
#    - Set the base case: `dp[len(s)] = True`. This means an empty string (the suffix
#      after the entire string `s` has been considered) can always be segmented.
#
# 2. Iteration (Backwards):
#    - Loop for each starting index `i` from `len(s) - 1` down to `0`.
#      This means we are trying to determine if `s[i:]` can be segmented.
#    - For each `i`, iterate through every word `w` in `wordDict`.
#      - Check if `s` has `w` as a prefix starting at index `i`.
#        This involves two checks:
#          a) Boundary check: `(i + len(w)) <= len(s)` (does `w` fit?).
#          b) Content check: `s[i : i + len(w)] == w` (is it the same word?).
#      - If both are true, it means `w` can be the first word of the segmentation of `s[i:]`.
#        Then, the possibility of segmenting `s[i:]` depends on whether the *remaining*
#        part of the string, `s[i + len(w):]`, can be segmented.
#        This information is already computed and stored in `dp[i + len(w)]`.
#        So, set `dp[i] = dp[i + len(w)]`.
#      - Optimization: If `dp[i]` becomes `True` after checking a word `w`, it means we've
#        found a way to segment `s[i:]`. We can `break` from the inner loop (over `wordDict`)
#        and move to the next `i`.
#
# 3. Result:
#    - The value `dp[0]` will indicate whether the entire string `s` (i.e., `s[0:]`) can be segmented.
#    - Return `dp[0]`.

# Example:
# s = "leetcode", wordDict = ["leet", "code"]
# dp array size = 8 + 1 = 9. Initialize with False, dp[8] = True.
# dp = [F, F, F, F, F, F, F, F, T]

# i = 7 ('e'):
#   w = "leet": (7+4) > 8. No.
#   w = "code": (7+4) > 8. No.
#   dp[7] remains False.
# dp = [F, F, F, F, F, F, F, F, T]

# i = 6 ('d'):
#   ... no word matches ...
#   dp[6] remains False.
# dp = [F, F, F, F, F, F, F, F, T]

# i = 5 ('o'):
#   ... no word matches ...
#   dp[5] remains False.
# dp = [F, F, F, F, F, F, F, F, T]

# i = 4 ('c'):
#   w = "leet": (4+4) <= 8. s[4:8] = "code". s[4:8] == "leet"? No.
#   w = "code": (4+4) <= 8. s[4:8] = "code". s[4:8] == "code"? Yes.
#     dp[4] = dp[4 + len("code")] = dp[4+4] = dp[8].
#     dp[8] is True. So, dp[4] = True.
#     Break from inner loop (wordDict).
# dp = [F, F, F, F, T, F, F, F, T]

# i = 3 ('t'):
#   ... no word matches that uses dp[i+len(w)] which is True ...
#   dp[3] remains False.
# dp = [F, F, F, F, T, F, F, F, T]

# i = 2 ('e'):
#   ... no word matches ...
#   dp[2] remains False.
# dp = [F, F, F, F, T, F, F, F, T]

# i = 1 ('e'):
#   ... no word matches ...
#   dp[1] remains False.
# dp = [F, F, F, F, T, F, F, F, T]

# i = 0 ('l'):
#   w = "leet": (0+4) <= 8. s[0:4] = "leet". s[0:4] == "leet"? Yes.
#     dp[0] = dp[0 + len("leet")] = dp[0+4] = dp[4].
#     dp[4] is True. So, dp[0] = True.
#     Break from inner loop.
# dp = [T, F, F, F, T, F, F, F, T]

# Loop finishes. Return dp[0] which is True.

# Edge cases:
# 1. `s = "a", wordDict = ["b"]`: dp[0] will be False (Correct).
# 2. `s = "", wordDict = ["a"]`: dp array size 1. dp[0]=True. Returns True (Correct, empty string can be segmented).
# 3. `s = "applepenapple", wordDict = ["apple", "pen"]`: dp[0] will be True (Correct).

# Time complexity:
# - Outer loop runs O(N) times, where N is the length of `s`.
# - Inner loop runs O(M) times, where M is the number of words in `wordDict`.
# - Inside the inner loop, string slicing `s[i : i + len(w)]` takes O(L) time,
#   where L is the length of the word `w` (max length of a word in `wordDict`).
# - Total: O(N * M * L).
#   If `wordDict` is converted to a set and average word length is considered,
#   and if we optimize string slicing (e.g. by hashing or Trie), it can be improved.
#   However, with direct slicing as shown, it's O(N * M * L_max).

# Space complexity:
# - O(N) for the DP array `dp`.
