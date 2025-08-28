# # 2552 - Maximum Sum of Distinct Subarrays With Length K
#
# Difficulty: Medium
#
# You are given an integer array nums and an integer k. Find the maximum subarray
# sum of all the subarrays of nums that meet the following conditions:
#
#
# The length of the subarray is k, and All the elements of the subarray are
# distinct.
#
#
# Return the maximum subarray sum of all the subarrays that meet the conditions.
# If no subarray meets the conditions, return 0.
#
# A subarray is a contiguous non-empty sequence of elements within an array.
#
#
# Example 1:
#
#
# Input: nums = [1,5,4,2,9,9,9], k = 3 Output: 15 Explanation: The subarrays of
# nums with length 3 are:
# - [1,5,4] which meets the requirements and has a sum of 10.
# - [5,4,2] which meets the requirements and has a sum of 11.
# - [4,2,9] which meets the requirements and has a sum of 15.
# - [2,9,9] which does not meet the requirements because the element 9 is
#   repeated.
# - [9,9,9] which does not meet the requirements because the element 9 is
#   repeated.
# We return 15 because it is the maximum subarray sum of all the subarrays that
# meet the conditions
#
#
# Example 2:
#
#
# Input: nums = [4,4,4], k = 3 Output: 0 Explanation: The subarrays of nums with
# length 3 are:
# - [4,4,4] which does not meet the requirements because the element 4 is
#   repeated.
# We return 0 because no subarrays meet the conditions.
#
#
#
# Constraints:
#
#
# 1 <= k <= nums.length <= 105 1 <= nums[i] <= 105
#

class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        
        # Initialize variables
        # To keep track of the maximum sum of subarrays with exactly k distinct elements
        max_sum = 0
        # Left pointer of the sliding window
        l = 0
        # Current sum of the elements in the window
        cur_sum = 0
        # Dictionary to keep track of counts of elements in the window
        counter = defaultdict(int)

        # Iterate through the array with the right pointer r
        for r in range(len(nums)):
            # Add the current element to the current sum
            cur_sum += nums[r]
            # Increment the count of the current element in the dictionary
            counter[nums[r]] += 1

            # If the window size exceeds k, slide the window
            if r - l + 1 > k:
                # Decrement the count of the element at the left pointer
                counter[nums[l]] -= 1
                # Remove the element from the dictionary if its count becomes 0
                if counter[nums[l]] == 0:
                    del counter[nums[l]]
                # Subtract the element at the left pointer from the current sum
                cur_sum -= nums[l]

                # Move the left pointer to the right
                l += 1

            # Check if the current window has exactly k distinct elements
            if r - l + 1 == k and len(counter) == k:
                # Update the maximum sum if the current sum is greater
                max_sum = max(max_sum, cur_sum)

        # Return the maximum sum of subarrays with exactly k distinct elements
        return max_sum