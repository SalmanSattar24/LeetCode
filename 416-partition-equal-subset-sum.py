# # 416 - Partition Equal Subset Sum
#
# Difficulty: Medium
#
# Given an integer array nums, return true if you can partition the array into two
# subsets such that the sum of the elements in both subsets is equal or false
# otherwise.
#
#
# Example 1:
#
#
# Input: nums = [1,5,11,5] Output: true Explanation: The array can be partitioned
# as [1, 5, 5] and [11].
#
#
# Example 2:
#
#
# Input: nums = [1,2,3,5] Output: false Explanation: The array cannot be
# partitioned into equal sum subsets.
#
#
#
# Constraints:
#
#
# 1 <= nums.length <= 200 1 <= nums[i] <= 100
#

from typing import List

class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        """
        Determines if the array 'nums' can be partitioned into two subsets
        such that the sum of elements in both subsets is equal.

        This is equivalent to finding if there's a subset in 'nums' that
        sums up to total_sum / 2.

        Args:
            nums (List[int]): A list of positive integers.

        Returns:
            bool: True if the array can be partitioned into two equal sum subsets,
                  False otherwise.
        """

        N = len(nums)
        total_sum = sum(nums) # Renamed from 'total' for clarity

        # If the total sum is odd, it's impossible to partition it into two equal sum subsets.
        if total_sum % 2 != 0:
            return False

        # The target sum for each subset will be half of the total sum.
        subset_sum = total_sum // 2

        # dp[i][j] will be True if a sum 'j' can be achieved using the first 'i' numbers from 'nums'.
        # Dimensions: (N+1) rows for considering 0 to N numbers,
        #             (subset_sum + 1) columns for sums from 0 to subset_sum.
        dp = [[False] * (subset_sum + 1) for _ in range(N + 1)]

        # Base case: A sum of 0 can always be achieved with any number of elements
        # (by choosing an empty subset).
        # So, the first column (dp[r][0]) is True for all rows 'r'.
        for r in range(N + 1):
            dp[r][0] = True

        # Note: dp[0][j] for j > 0 is implicitly False due to initialization,
        # which is correct (0 elements cannot make a sum > 0).

        # Fill the DP table.
        # 'r' iterates from 1 to N, representing considering the first 'r' numbers.
        # The r-th number is nums[r-1] (0-indexed).
        for r in range(1, N + 1):
            current_num = nums[r - 1] # The current number being considered

            # 'c' iterates from 1 to subset_sum, representing the current target sum.
            for c in range(1, subset_sum + 1):
                # Option 1: Can we make sum 'c' *without* including current_num?
                # This is true if we could make sum 'c' using the first 'r-1' numbers.
                can_make_sum_without_current = dp[r - 1][c]

                # Option 2: Can we make sum 'c' *by including* current_num?
                # This is only possible if c >= current_num.
                # If so, it's true if we could make the remaining sum (c - current_num)
                # using the first 'r-1' numbers.
                can_make_sum_with_current = False
                if c >= current_num:
                    can_make_sum_with_current = dp[r - 1][c - current_num]

                # dp[r][c] is true if either option is possible.
                # This is the corrected line to avoid IndexError:
                dp[r][c] = can_make_sum_without_current or can_make_sum_with_current
                # Alternatively, in one line with short-circuiting:
                # dp[r][c] = dp[r - 1][c] or (c >= current_num and dp[r - 1][c - current_num])


        # The final answer is whether the 'subset_sum' can be achieved using all 'N' numbers.
        return dp[N][subset_sum]

# Algorithm Explanation (Subset Sum DP):
# 1. Calculate `total_sum`. If odd, return `False`.
# 2. Target `subset_sum = total_sum / 2`.
# 3. Create `dp[N+1][subset_sum+1]` table. `dp[i][j]` means "can sum `j` be made using first `i` numbers?".
# 4. Base Cases:
#    - `dp[r][0] = True` (sum 0 is always possible with an empty set).
#    - `dp[0][j] = False` for `j > 0` (no numbers cannot make a positive sum).
# 5. Iterate `i` from 1 to `N` (for each number `nums[i-1]`):
#    Iterate `j` from 1 to `subset_sum` (for each target sum):
#      - `current_num = nums[i-1]`
#      - `dp[i][j] = dp[i-1][j]` (Option: don't include `current_num`)
#      - `if j >= current_num:`
#          `dp[i][j] = dp[i][j] or dp[i-1][j - current_num]` (Option: include `current_num`)
# 6. Result is `dp[N][subset_sum]`.

# Time Complexity: O(N * subset_sum)
# Space Complexity: O(N * subset_sum) - Can be optimized to O(subset_sum)
