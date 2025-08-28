# # 287 - Find the Duplicate Number
#
# Difficulty: Medium
#
# Given an array of integers nums containing n + 1 integers where each integer is
# in the range [1, n] inclusive.
#
# There is only one repeated number in nums, return this repeated number.
#
# You must solve the problem without modifying the array nums and using only
# constant extra space.
#
#
# Example 1:
#
#
# Input: nums = [1,3,4,2,2] Output: 2
#
#
# Example 2:
#
#
# Input: nums = [3,1,3,4,2] Output: 3
#
#
# Example 3:
#
#
# Input: nums = [3,3,3,3,3] Output: 3
#
#
# Constraints:
#
#
# 1 <= n <= 105 nums.length == n + 1 1 <= nums[i] <= n All the integers in nums
# appear only once except for precisely one integer which appears two or more
# times.
#
#
#
# Follow up:
#
#
# How can we prove that at least one duplicate number must exist in nums? Can you
# solve the problem in linear runtime complexity?
#

class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # Initialize two pointers, both starting at the first element
        slow, fast = 0, 0

        # Phase 1: Finding the intersection point of the two runners
        while True:
            # Move slow pointer one step at a time
            slow = nums[slow]
            # Move fast pointer two steps at a time
            fast = nums[nums[fast]]

            # If the two pointers meet, there is a cycle
            if slow == fast:
                break
        
        # Phase 2: Finding the entrance to the cycle
        # Initialize a new pointer starting at the first element
        slow2 = 0

        while True:
            # Move both pointers one step at a time
            slow2 = nums[slow2]
            slow = nums[slow]

            # When the two pointers meet, they are at the entrance to the cycle
            if slow2 == slow:
                return slow