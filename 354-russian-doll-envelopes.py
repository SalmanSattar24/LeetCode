# # 354 - Russian Doll Envelopes
#
# Difficulty: Hard
#
# You are given a 2D array of integers envelopes where envelopes[i] = [wi, hi]
# represents the width and the height of an envelope.
#
# One envelope can fit into another if and only if both the width and height of
# one envelope are greater than the other envelope's width and height.
#
# Return the maximum number of envelopes you can Russian doll (i.e., put one
# inside the other).
#
# Note: You cannot rotate an envelope.
#
#
# Example 1:
#
#
# Input: envelopes = [[5,4],[6,4],[6,7],[2,3]] Output: 3 Explanation: The maximum
# number of envelopes you can Russian doll is 3 ([2,3] => [5,4] => [6,7]).
#
#
# Example 2:
#
#
# Input: envelopes = [[1,1],[1,1],[1,1]] Output: 1
#
#
#
# Constraints:
#
#
# 1 <= envelopes.length <= 105 envelopes[i].length == 2 1 <= wi, hi <= 105
#

from typing import List
from bisect import bisect_left # For the LIS algorithm

class Solution:
    def maxEnvelopes(self, envelopes: List[List[int]]) -> int:
        """
        Calculates the maximum number of envelopes that can be "Russian dolled"
        (one inside another). An envelope [w1, h1] can fit into another
        envelope [w2, h2] if w1 < w2 and h1 < h2.

        Args:
            envelopes: A list of lists, where each inner list [width, height]
                       represents an envelope.

        Returns:
            The maximum number of envelopes that can be nested.
        """

        # Step 1: Sort the envelopes.
        # Sort by width in ascending order (x[0]).
        # If widths are the same, sort by height in *descending* order (-x[1]).
        # This sorting is crucial to correctly transform the problem into an LIS problem on heights.
        envelopes.sort(key = lambda x : (x[0], -x[1]))

        # Step 2: Extract the heights from the sorted envelopes.
        # After sorting, we only need to find the LIS of the heights.
        heights = [h for w, h in envelopes]

        # Step 3: Find the Longest Increasing Subsequence (LIS) of the heights.
        # 'dp' will store the smallest ending element of an increasing subsequence
        # of a certain length. For example, dp[i] is the smallest ending height of an
        # increasing subsequence of envelopes of length i+1.
        # The list 'dp' is always kept sorted.
        dp = [] # This list effectively stores the "tails" of active LIS candidates.

        # Iterate through each height from the processed envelopes.
        for h in heights:
            # `bisect_left(dp, h)` finds the insertion point for 'h' in the sorted list 'dp'.
            # It returns an index 'pos' such that all dp[j] for j < pos have dp[j] < h,
            # and all dp[j] for j >= pos have dp[j] >= h.
            # This means it finds the first element in 'dp' that is greater than or equal to 'h'.
            pos = bisect_left(dp, h)

            # If 'pos' is equal to the current length of 'dp', it means 'h' is greater
            # than all elements currently in 'dp'.
            # This implies that 'h' can extend the longest increasing subsequence found so far.
            if pos == len(dp):
                dp.append(h) # Append 'h' to 'dp', increasing the length of the LIS.
            else:
                # If 'pos' is less than the length of 'dp', it means there is an element
                # dp[pos] such that dp[pos] >= h.
                # We replace dp[pos] with 'h'.
                # This is because 'h' can start an increasing subsequence of the same length
                # (pos + 1) as the one ending with the old dp[pos], but 'h' is smaller or equal.
                # A smaller ending element for an LIS of a given length is always better,
                # as it provides more opportunities for future elements to extend this subsequence.
                dp[pos] = h

        # The length of the 'dp' list at the end is the length of the
        # Longest Increasing Subsequence of heights, which corresponds to the
        # maximum number of envelopes that can be nested.
        return len(dp) # Return the length of dp.
