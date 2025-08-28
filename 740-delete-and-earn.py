# # 740 - Delete and Earn
#
# Difficulty: Medium
#
# You are given an integer array nums. You want to maximize the number of points
# you get by performing the following operation any number of times:
#
#
# Pick any nums[i] and delete it to earn nums[i] points. Afterwards, you must
# delete every element equal to nums[i] - 1 and every element equal to nums[i] +
# 1.
#
#
# Return the maximum number of points you can earn by applying the above operation
# some number of times.
#
#
# Example 1:
#
#
# Input: nums = [3,4,2] Output: 6 Explanation: You can perform the following
# operations:
# - Delete 4 to earn 4 points. Consequently, 3 is also deleted. nums = [2].
# - Delete 2 to earn 2 points. nums = [].
# You earn a total of 6 points.
#
#
# Example 2:
#
#
# Input: nums = [2,2,3,3,3,4] Output: 9 Explanation: You can perform the following
# operations:
# - Delete a 3 to earn 3 points. All 2's and 4's are also deleted. nums = [3,3].
# - Delete a 3 again to earn 3 points. nums = [3].
# - Delete a 3 once more to earn 3 points. nums = [].
# You earn a total of 9 points.
#
#
# Constraints:
#
#
# 1 <= nums.length <= 2 * 104 1 <= nums[i] <= 104
#

from typing import List
from collections import defaultdict # Used to store the total points for each number

class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:
        """
        Calculates the maximum points that can be earned by deleting numbers from a list.
        If you delete a number `num` to earn `num` points, you must also delete all
        elements equal to `num - 1` and `num + 1`.

        This problem can be reframed as a variation of the "House Robber" problem.

        Args:
            nums (List[int]): A list of integers.

        Returns:
            int: The maximum points that can be earned.
        """

        # --- Step 1: Preprocess the numbers to calculate total points for each unique number ---

        # 'points' will be a dictionary where keys are the numbers present in 'nums',
        # and values are the total sum of points that can be earned by picking that number.
        # For example, if nums = [2, 2, 3, 3, 3, 4], then points will be:
        # {2: 4 (2+2), 3: 9 (3+3+3), 4: 4}
        points = defaultdict(int)

        # Iterate through the input list 'nums'.
        for n in nums:
            # For each number 'n', add 'n' to its corresponding entry in the 'points' dictionary.
            # This accumulates the total value if we decide to "earn" this number.
            points[n] += n

        # --- Step 2: Prepare for Dynamic Programming (House Robber style) ---

        # Get a sorted list of unique numbers that were present in the original 'nums' list.
        # Sorting is crucial because the "delete num-1 and num+1" rule depends on the
        # numerical values, not their original positions.
        # We only care about the unique numbers because if we pick a number, we earn all its occurrences.
        # Example: if original nums was [2,3,2,4,3,3], unique sorted nums will be [2,3,4].
        # The 'points' map will hold {2:4, 3:9, 4:4}.
        # We will iterate through these sorted unique numbers.
        unique_sorted_nums = sorted(list(set(nums))) # Renamed for clarity from 'nums'

        # If there are no numbers after processing (e.g., input nums was empty),
        # then no points can be earned.
        if not unique_sorted_nums:
            return 0

        # --- Step 3: Dynamic Programming (House Robber Pattern) ---
        # We use two variables to keep track of the maximum points earned:
        # 'earn2': Represents the maximum points earned *including* the previously considered number
        #          (from `unique_sorted_nums`).
        # 'earn1': Represents the maximum points earned *excluding* the previously considered number.
        #          This is equivalent to the maximum points earned up to the number *before*
        #          the previously considered number.

        # Initialize 'earn1' and 'earn2' to 0.
        # 'earn1' can be thought of as max points from `nums[i-2]`
        # 'earn2' can be thought of as max points from `nums[i-1]`
        earn1 = 0 # Max points if we didn't take the previous element (nums[i-1])
        earn2 = 0 # Max points if we could potentially take the previous element (nums[i-1])

        # Iterate through the sorted list of unique numbers.
        for i in range(len(unique_sorted_nums)):
            # 'current_num' is the number we are currently considering from our sorted unique list.
            current_num = unique_sorted_nums[i]
            # 'cur_earn' is the total points obtained if we choose to "earn" 'current_num'.
            # This value comes from our precomputed 'points' map.
            cur_earn = points[current_num]

            # --- Decision Point: To take 'current_num' or not ---
            # This decision depends on whether 'current_num' is adjacent to the
            # previously considered number (`unique_sorted_nums[i-1]`).

            # Check if 'current_num' is 'previous_num + 1'.
            # This condition `i > 0` is important to avoid index out of bounds for `unique_sorted_nums[i-1]`.
            if i > 0 and current_num == unique_sorted_nums[i-1] + 1:
                # If 'current_num' is adjacent to the previous number (e.g., current is 4, prev was 3),
                # we cannot take both `current_num` and `unique_sorted_nums[i-1]`.
                # So, if we take `cur_earn` (from `current_num`):
                #   - We must have skipped `unique_sorted_nums[i-1]`.
                #   - The points from before `unique_sorted_nums[i-1]` would be `earn1`.
                #   - So, total points = `cur_earn + earn1`.
                # If we don't take `cur_earn`:
                #   - The max points remain `earn2` (max points up to `unique_sorted_nums[i-1]`).
                # We choose the maximum of these two options for the new `earn2`.

                # Store the old `earn2` because it will become the new `earn1`.
                temp = earn2
                # Update `earn2`: max points if we consider up to `current_num`.
                earn2 = max(cur_earn + earn1, earn2)
                # Update `earn1`: max points if we consider up to `unique_sorted_nums[i-1]` but don't take it.
                # This is the `earn2` from the previous step.
                earn1 = temp

            else:
                # If 'current_num' is NOT adjacent to the previous number
                # (e.g., current is 5, prev was 3, or this is the first number `i=0`),
                # we can take `cur_earn` without any conflict with `unique_sorted_nums[i-1]`.
                # If we take `cur_earn`:
                #   - We add it to the maximum points earned up to the previous number (`earn2`),
                #     because taking `current_num` doesn't force us to skip `unique_sorted_nums[i-1]`.
                #   - So, total points = `cur_earn + earn2`.
                # (Note: This is slightly different from the standard House Robber where you always add to earn1.
                # Here, if non-adjacent, taking current_num means you *could* have taken the previous one.
                # So, the new max (earn2) is simply the old max (earn2) + current_num's points.)

                # Store the old `earn2`.
                temp = earn2
                # Update `earn2`: max points if we consider up to `current_num`.
                # Since there's no adjacency conflict, we can add `cur_earn` to the
                # maximum points achieved up to the previous number (`earn2`).
                earn2 = cur_earn + earn2 # If we take current, we add to the max we had before.
                # Update `earn1`.
                earn1 = temp

        # After iterating through all unique sorted numbers, 'earn2' will hold the
        # maximum points that can be earned according to the rules.
        # This is because 'earn2' always represents the maximum points considering
        # the last element processed in the loop.
        return earn2

# Algorithm Explanation (Connection to House Robber):
# 1. Preprocessing:
#    - Create a `points` map: `number -> total_value_of_this_number`.
#      (e.g., if `nums = [2,2,3]`, then `points = {2:4, 3:3}`).
#    - Get a sorted list of unique numbers from `nums`. Let this be `unique_sorted_nums`.
#
# 2. Dynamic Programming:
#    - Iterate through `unique_sorted_nums`. For each `num_i` in this list:
#    - We want to decide whether to "rob" (take) `num_i` or not.
#    - If we take `num_i`, we get `points[num_i]`.
#    - The constraint is: if we take `num_i`, we cannot take `num_j` if `num_j == num_i - 1`.
#      (The `num_i + 1` constraint is implicitly handled because we iterate in sorted order;
#       if we didn't take `num_i`, we might take `num_i+1` later. If we did take `num_i`,
#       the decision for `num_i+1` will consider this).
#
#    - Let `dp[i]` be the max points considering numbers up to `unique_sorted_nums[i]`.
#    - If `unique_sorted_nums[i]` is NOT `unique_sorted_nums[i-1] + 1` (i.e., they are not adjacent):
#      We can take `unique_sorted_nums[i]`. The points would be `points[unique_sorted_nums[i]] + dp[i-1]`.
#      (Here `dp[i-1]` means max points from previous non-conflicting state).
#      The code uses `earn1` and `earn2` to optimize space from O(N) for `dp` array to O(1).
#      `earn2` = max points ending at or before previous element.
#      `earn1` = max points ending at or before element before previous.
#
#    - If `unique_sorted_nums[i] == unique_sorted_nums[i-1] + 1` (they are adjacent):
#      We have two choices:
#        a) Take `unique_sorted_nums[i]`: Total points = `points[unique_sorted_nums[i]] + earn1`
#           (since we can't take `unique_sorted_nums[i-1]`, we take max points from `i-2`).
#        b) Don't take `unique_sorted_nums[i]`: Total points = `earn2`
#           (max points up to `unique_sorted_nums[i-1]`).
#      The new `earn2` becomes `max(choice_a, choice_b)`.
#
#    - The variables `earn1` and `earn2` are updated in each step to reflect these choices,
#      similar to the space-optimized solution for the House Robber problem.
#      `earn2` always stores the maximum possible score considering the current number (either by taking it or not).
#      `earn1` stores the maximum score from the previous state, which is needed if the current and previous numbers are adjacent.

# Example: nums = [2, 2, 3, 3, 3, 4]
# points = {2:4, 3:9, 4:4}
# unique_sorted_nums = [2, 3, 4]
# earn1 = 0, earn2 = 0

# i = 0, current_num = 2, cur_earn = 4:
#   Not adjacent (i=0). temp = 0. earn2 = 4+0 = 4. earn1 = 0.
#   (earn1=0, earn2=4)

# i = 1, current_num = 3, cur_earn = 9:
#   Adjacent (3 == 2+1). temp = 4. earn2 = max(9+0, 4) = max(9,4) = 9. earn1 = 4.
#   (earn1=4, earn2=9) -> Max score if we end with 3 is 9 (by taking 3, skipping 2). Max score if we ended with 2 was 4.

# i = 2, current_num = 4, cur_earn = 4:
#   Adjacent (4 == 3+1). temp = 9. earn2 = max(4+4, 9) = max(8,9) = 9. earn1 = 9.
#   (earn1=9, earn2=9) -> Max score if we end with 4:
#                           - Take 4 (4 points) + earn1 (max up to 2, which is 4) = 8
#                           - Don't take 4, max up to 3 (which is 9)
#                         So, max is 9.

# Return earn2 = 9.
# Correct choices: Take 3s (9 points), skip 2s and 4s. Or take 2s and 4s (4+4=8 points). Max is 9.
