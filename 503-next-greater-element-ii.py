# # 503 - Next Greater Element II
#
# Difficulty: Medium
#
# Given a circular integer array nums (i.e., the next element of nums[nums.length
# - 1] is nums[0]), return the next greater number for every element in nums.
#
# The next greater number of a number x is the first greater number to its
# traversing-order next in the array, which means you could search circularly to
# find its next greater number. If it doesn't exist, return -1 for this number.
#
#
# Example 1:
#
#
# Input: nums = [1,2,1] Output: [2,-1,2] Explanation: The first 1's next greater
# number is 2; The number 2 can't find next greater number. The second 1's next
# greater number needs to search circularly, which is also 2.
#
#
# Example 2:
#
#
# Input: nums = [1,2,3,4,3] Output: [2,3,4,-1,4]
#
#
#
# Constraints:
#
#
# 1 <= nums.length <= 104 -109 <= nums[i] <= 109
#

class Solution:
    def nextGreaterElements(self, nums: List[int]) -> List[int]:
        # Get the length of the input list
        l = len(nums)

        # Initialize an empty stack to keep track of elements and their indices
        stack = []

        # Initialize the result list with -1 for each element in nums
        res = [-1] * l

        # Iterate over the array twice to handle the circular nature
        for i in range((l * 2) - 1):
            # Use modulo to wrap around the index for the circular array
            i %= l

            # While the stack is not empty and the current number is greater than the top element of the stack
            while stack and nums[i] > stack[-1][0]:
                # Pop the top element from the stack
                val, index = stack.pop()
                # Update the result for the popped element with the current number
                res[index] = nums[i]

            # Push the current number and its index onto the stack
            stack.append((nums[i], i))

        # Return the result list
        return res