# # 264 - Ugly Number II
#
# Difficulty: Medium
#
# An ugly number is a positive integer whose prime factors are limited to 2, 3,
# and 5.
#
# Given an integer n, return the nth ugly number.
#
#
# Example 1:
#
#
# Input: n = 10 Output: 12 Explanation: [1, 2, 3, 4, 5, 6, 8, 9, 10, 12] is the
# sequence of the first 10 ugly numbers.
#
#
# Example 2:
#
#
# Input: n = 1 Output: 1 Explanation: 1 has no prime factors, therefore all of its
# prime factors are limited to 2, 3, and 5.
#
#
#
# Constraints:
#
#
# 1 <= n <= 1690
#

class Solution:
    def nthUglyNumber(self, n: int) -> int:
        
        nums = [1]
        # ptr2, ptr3, ptr5 are pointers for 2, 3 and 5 starting from 1
        ptr2, ptr3, ptr5 = 0, 0, 0

        for i in range(1, n):
            
            next_num = min(
                nums[ptr2] * 2, nums[ptr3] * 3, nums[ptr5] * 5
            )

            nums.append(next_num)

            if next_num == nums[ptr2] * 2:
                ptr2 += 1
            if next_num == nums[ptr3] * 3:
                ptr3 += 1
            if next_num == nums[ptr5] * 5:
                ptr5 += 1
             
        return nums[n - 1]