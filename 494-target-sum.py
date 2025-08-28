# # 494 - Target Sum
#
# Difficulty: Medium
#
# You are given an integer array nums and an integer target.
#
# You want to build an expression out of nums by adding one of the symbols '+' and
# '-' before each integer in nums and then concatenate all the integers.
#
#
# For example, if nums = [2, 1], you can add a '+' before 2 and a '-' before 1 and
# concatenate them to build the expression "+2-1".
#
#
# Return the number of different expressions that you can build, which evaluates
# to target.
#
#
# Example 1:
#
#
# Input: nums = [1,1,1,1,1], target = 3 Output: 5 Explanation: There are 5 ways to
# assign symbols to make the sum of nums be target 3. -1 + 1 + 1 + 1 + 1 = 3 +1 -
# 1 + 1 + 1 + 1 = 3 +1 + 1 - 1 + 1 + 1 = 3 +1 + 1 + 1 - 1 + 1 = 3 +1 + 1 + 1 + 1 -
# 1 = 3
#
#
# Example 2:
#
#
# Input: nums = [1], target = 1 Output: 1
#
#
#
# Constraints:
#
#
# 1 <= nums.length <= 20 0 <= nums[i] <= 1000 0 <= sum(nums[i]) <= 1000 -1000 <=
# target <= 1000
#

from typing import List

class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        """
        Calculates the number of different expressions that can be built by
        adding '+' or '-' before each integer in nums, which evaluate to target.

        This solution uses dynamic programming by transforming the problem into
        a "count of subsets with a given sum" problem.

        Args:
            nums (List[int]): An array of integers. Elements are assumed to be non-negative
                              based on common interpretations of this problem type and examples.
                              If nums[i] can be negative, the problem statement "adding one
                              of the symbols '+' and '-' before each integer" means we'd still
                              operate on their given values. The transformation used here assumes
                              we're looking for a subset of original numbers that effectively get
                              a positive contribution in a modified sum.
            target (int): The target sum of the expression.

        Returns:
            int: The number of different expressions that evaluate to target.
        """
        total_sum = sum(nums)

        # Let S_plus be the sum of numbers with '+' sign, S_minus_val be sum of numbers with '-' sign.
        # S_plus - S_minus_val = target
        # S_plus + S_minus_val = total_sum
        # Adding them: 2 * S_plus = target + total_sum
        # S_plus = (target + total_sum) / 2

        # Check if a valid S_plus is possible
        if (target + total_sum) < 0 or (target + total_sum) % 2 != 0:
            return 0  # S_plus would be negative or not an integer, impossible.

        s_plus_target = (target + total_sum) // 2

        N = len(nums)

        # dp[i][j] = number of ways to get sum 'j' using the first 'i' numbers from 'nums'.
        # Dimensions: (N+1) rows for 0 to N numbers,
        #             (s_plus_target + 1) columns for sums from 0 to s_plus_target.
        dp = [[0] * (s_plus_target + 1) for _ in range(N + 1)]

        # Base case: There is one way to achieve a sum of 0 with 0 numbers (the empty set).
        dp[0][0] = 1

        # Fill the DP table
        # 'r' iterates from 1 to N, representing considering the first 'r' numbers.
        # The r-th number in 0-indexed 'nums' is nums[r-1].
        for r in range(1, N + 1):
            current_num = nums[r - 1] # The number being considered from the input array

            # 'c' iterates from 0 to s_plus_target, representing the current target sum
            # for the subset S_plus.
            for c in range(s_plus_target + 1):
                # Option 1: Ways to make sum 'c' *without* including current_num.
                # This is simply the number of ways to make sum 'c' using the first 'r-1' numbers.
                dp[r][c] = dp[r - 1][c]

                # Option 2: Ways to make sum 'c' *by including* current_num.
                # This is only possible if the current sum 'c' is greater than or equal to current_num.
                if c >= current_num:
                    # Add the number of ways to make the remaining sum (c - current_num)
                    # using the first 'r-1' numbers.
                    dp[r][c] += dp[r - 1][c - current_num]

        # The final answer is the number of ways to achieve 's_plus_target' using all 'N' numbers.
        return dp[N][s_plus_target]

# Algorithm Explanation (Subset Sum Count DP):
# 1. Calculate `total_sum = sum(nums)`.
# 2. Transform the problem: We need to find a subset of `nums` whose sum is `S_plus = (target + total_sum) / 2`.
#    Let this target sum for the subset be `s_plus_target`.
# 3. Validate `s_plus_target`:
#    - If `(target + total_sum)` is negative, `s_plus_target` would be negative. Since `nums[i] >= 0` (common assumption),
#      this is impossible. Return 0. (If `nums[i]` can be negative, this check might need adjustment, but the transformation
#      is usually applied to `abs(nums[i])` or the problem is simplified to non-negative `nums[i]`).
#    - If `(target + total_sum)` is odd, `s_plus_target` is not an integer. Impossible. Return 0.
# 4. Create `dp[N+1][s_plus_target+1]` table. `dp[i][j]` = number of ways to make sum `j` using first `i` numbers.
# 5. Base Case: `dp[0][0] = 1` (one way to make sum 0 with no numbers: choose the empty set).
#    All other `dp[0][j]` are 0.
# 6. Iterate `i` from 1 to `N` (for each number `nums[i-1]`):
#    Iterate `j` from 0 to `s_plus_target` (for each target sum for the subset):
#      - `current_num = nums[i-1]`
#      - Initialize `dp[i][j] = dp[i-1][j]` (ways *without* including `current_num`).
#      - `if j >= current_num:`
#          `dp[i][j] += dp[i-1][j - current_num]` (add ways *with* including `current_num`).
# 7. Result is `dp[N][s_plus_target]`.

# Example: nums = [1,1,1,1,1], target = 3
# total_sum = 5
# s_plus_target = (3 + 5) / 2 = 8 / 2 = 4
# We need to find the number of subsets of [1,1,1,1,1] that sum to 4.
# N = 5, s_plus_target = 4. dp table size (6 x 5).
# dp[0][0] = 1
# ... (after filling the table) ...
# dp[5][4] will be 5 (subsets are {1,1,1,1} - choosing any 4 of the 5 ones).
# This matches the example output.

# Example: nums = [0,0,1], target = 1
# total_sum = 1
# s_plus_target = (1 + 1) / 2 = 1
# N = 3, s_plus_target = 1. dp table size (4 x 2).
# dp[0][0] = 1, dp[0][1] = 0
# r=1 (num=0): dp[1][0]=dp[0][0]+dp[0][0]=2, dp[1][1]=dp[0][1]+dp[0][1]=0.  dp[1]=[2,0]
# r=2 (num=0): dp[2][0]=dp[1][0]+dp[1][0]=4, dp[2][1]=dp[1][1]+dp[1][1]=0.  dp[2]=[4,0]
# r=3 (num=1): dp[3][0]=dp[2][0]=4.
#              dp[3][1]=dp[2][1] (0) + dp[2][1-1]=dp[2][0] (4) = 4. dp[3]=[4,4]
# Result: dp[3][1] = 4. Correct.

# Time Complexity: O(N * s_plus_target)
# Space Complexity: O(N * s_plus_target) - Can be optimized to O(s_plus_target) using only 1D DP array.
