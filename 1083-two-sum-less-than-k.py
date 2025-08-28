# # 1083 - Two Sum Less Than K
#
# Difficulty: Easy
#
# Given an array nums of integers and integer k, return the maximum sum such that
# there exists i < j with nums[i] + nums[j] = sum and sum < k. If no i, j exist
# satisfying this equation, return -1.
#
#
# Example 1:
#
#
# Input: nums = [34,23,1,24,75,33,54,8], k = 60 Output: 58 Explanation: We can use
# 34 and 24 to sum 58 which is less than 60.
#
#
# Example 2:
#
#
# Input: nums = [10,20,30], k = 15 Output: -1 Explanation: In this case it is not
# possible to get a pair sum less that 15.
#
#
#
# Constraints:
#
#
# 1 <= nums.length <= 100 1 <= nums[i] <= 1000 1 <= k <= 2000
#

class Solution:
    def twoSumLessThanK(self, nums: List[int], k: int) -> int:
        # Sort the input array to enable the two-pointer approach
        # This allows us to explore candidate pairs efficiently
        nums = sorted(nums)

        # Initialize two pointers: 'left' starts at 0, 'right' at end of the array
        left, right = 0, len(nums) - 1

        # This will store the maximum valid sum found (initialized to -1 as default)
        max_sum = -1

        # Loop as long as left pointer is strictly before the right pointer
        while left < right:
            # Compute sum of current pair
            current = nums[left] + nums[right]

            # Case 1: Valid pair found (sum < k)
            if current < k:
                # Update max_sum if this pair's sum is larger than current max
                max_sum = max(max_sum, current)

                # Move the left pointer rightward to explore a larger number
                # (which might yield a bigger valid sum)
                left += 1

            # Case 2: Sum is too large or equal to k; shrink window from the right
            else:
                right -= 1

        # After scanning all valid pairs, return the best result (or -1 if none found)
        return max_sum
