# # 3291 - Find if Array Can Be Sorted
#
# Difficulty: Medium
#
# You are given a 0-indexed array of positive integers nums.
#
# In one operation, you can swap any two adjacent elements if they have the same
# number of set bits. You are allowed to do this operation any number of times
# (including zero).
#
# Return true if you can sort the array in ascending order, else return false.
#
#
# Example 1:
#
#
# Input: nums = [8,4,2,30,15] Output: true Explanation: Let's look at the binary
# representation of every element. The numbers 2, 4, and 8 have one set bit each
# with binary representation "10", "100", and "1000" respectively. The numbers 15
# and 30 have four set bits each with binary representation "1111" and "11110". We
# can sort the array using 4 operations:
# - Swap nums[0] with nums[1]. This operation is valid because 8 and 4 have one
#   set bit each. The array becomes [4,8,2,30,15].
# - Swap nums[1] with nums[2]. This operation is valid because 8 and 2 have one
#   set bit each. The array becomes [4,2,8,30,15].
# - Swap nums[0] with nums[1]. This operation is valid because 4 and 2 have one
#   set bit each. The array becomes [2,4,8,30,15].
# - Swap nums[3] with nums[4]. This operation is valid because 30 and 15 have four
#   set bits each. The array becomes [2,4,8,15,30].
# The array has become sorted, hence we return true. Note that there may be other
# sequences of operations which also sort the array.
#
#
# Example 2:
#
#
# Input: nums = [1,2,3,4,5] Output: true Explanation: The array is already sorted,
# hence we return true.
#
#
# Example 3:
#
#
# Input: nums = [3,16,8,4,2] Output: false Explanation: It can be shown that it is
# not possible to sort the input array using any number of operations.
#
#
#
# Constraints:
#
#
# 1 <= nums.length <= 100 1 <= nums[i] <= 28
#

class Solution:
    def canSortArray(self, nums: List[int]) -> bool:
        # Helper function to count the number of set bits in a number
        def count_bits(n):
            return bin(n).count("1")

        # Initialize the current minimum and maximum with the first element
        cur_min, cur_max = nums[0], nums[0]
        # Initialize the previous maximum to negative infinity
        prev_max = float("-inf")

        # Iterate through each number in the array
        for n in nums:
            # If the number of set bits in the current number is the same as in cur_min
            if count_bits(n) == count_bits(cur_min):
                # Update the current minimum and maximum
                cur_min = min(cur_min, n)
                cur_max = max(cur_max, n)
            else:
                # If the current minimum is less than the previous maximum, return False
                if cur_min < prev_max:
                    return False
                # Update the previous maximum to the current maximum
                prev_max = cur_max
                # Reset the current minimum and maximum to the current number
                cur_min, cur_max = n, n

        # Final check to ensure the last segment is sorted correctly
        if prev_max > cur_min:
            return False
        # If all checks pass, return True
        return True

