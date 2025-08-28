# # 474 - Ones and Zeroes
#
# Difficulty: Medium
#
# You are given an array of binary strings strs and two integers m and n.
#
# Return the size of the largest subset of strs such that there are at most m 0's
# and n 1's in the subset.
#
# A set x is a subset of a set y if all elements of x are also elements of y.
#
#
# Example 1:
#
#
# Input: strs = ["10","0001","111001","1","0"], m = 5, n = 3 Output: 4
# Explanation: The largest subset with at most 5 0's and 3 1's is {"10", "0001",
# "1", "0"}, so the answer is 4. Other valid but smaller subsets include {"0001",
# "1"} and {"10", "1", "0"}. {"111001"} is an invalid subset because it contains 4
# 1's, greater than the maximum of 3.
#
#
# Example 2:
#
#
# Input: strs = ["10","0","1"], m = 1, n = 1 Output: 2 Explanation: The largest
# subset is {"0", "1"}, so the answer is 2.
#
#
#
# Constraints:
#
#
# 1 <= strs.length <= 600 1 <= strs[i].length <= 100 strs[i] consists only of
# digits '0' and '1'. 1 <= m, n <= 100
#

from typing import List

class Solution:
    def findMaxForm(self, strs: List[str], m: int, n: int) -> int:
        """
        Finds the maximum number of strings that can be formed from a given list of binary strings,
        subject to constraints on the maximum allowed number of zeros ('0') and ones ('1').

        Args:
            strs: A list of binary strings.
            m: The maximum allowed number of zeros.
            n: The maximum allowed number of ones.

        Returns:
            The maximum number of strings that can be formed within the given constraints.
        """

        L = len(strs) # Store the length of the input list of strings

        def zerosOnesCount(string):
            """
            Helper function to count the number of ones and zeros in a string.

            Args:
                string: The binary string to count.

            Returns:
                A tuple: (number of ones, number of zeros).
            """
            return (string.count('1'), string.count('0')) # Returns ones count first, zeros second

        # Use memoization to store results for previously computed states,
        # Avoids redundant calculations through dynamic programming.
        memo = {}

        def backtrack(index, zeros, ones):
            """
            Recursive backtracking function to explore all possible combinations of strings.

            Args:
                index: The index of the current string being considered.
                zeros: The remaining number of allowed zeros.
                ones: The remaining number of allowed ones.

            Returns:
                The maximum number of strings that can be formed from the current state.
            """
            # Base case: If all strings have been considered, return 0
            if index == L:
                return 0

            # Create a state tuple to use as a key for memoization
            state = (index, zeros, ones)

            # If this state is in the memo, we have already computed the result, so return it
            if state in memo:
                return memo[state]

            # Option 1: Skip the current string and move to the next
            skipped = 0 + backtrack(index + 1, zeros, ones)

            # Option 2: Try to take the current string if sufficient zeros and ones are available.
            ones_count, zeros_count = zerosOnesCount(strs[index]) # Retrieve counts of ones and zeros

            taken = 0
            if zeros >= zeros_count and ones >= ones_count:
                # If the current string can be taken, move to the next index, decrement available zeros and ones
                taken = 1 + backtrack(index + 1, zeros - zeros_count, ones - ones_count)

            # Store the result of the maximum between skipping and taking in the memo and return
            memo[state] = max(skipped, taken)
            return memo[state]

        # Initiate the backtracking process from the start, using available zeros and ones
        return backtrack(0, m, n)
