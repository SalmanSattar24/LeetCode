# # 892 - Shortest Subarray with Sum at Least K
#
# Difficulty: Hard
#
# Given an integer array nums and an integer k, return the length of the shortest
# non-empty subarray of nums with a sum of at least k. If there is no such
# subarray, return -1.
#
# A subarray is a contiguous part of an array.
#
#
# Example 1: Input: nums = [1], k = 1 Output: 1 Example 2: Input: nums = [1,2], k
# = 4 Output: -1 Example 3: Input: nums = [2,-1,2], k = 3 Output: 3
#
#
# Constraints:
#
#
# 1 <= nums.length <= 105 -105 <= nums[i] <= 105 1 <= k <= 109
#

class Solution:
    def shortestSubarray(self, nums: List[int], k: int) -> int:
        
        # need a deque with monotonic increasing order
        increasing_deque = deque() # contains (prefix_sum, index)
        cur_sum = 0
        min_len = float('inf')

        for r in range(len(nums)):

            cur_sum += nums[r]
            
            '''
            check if you have a valid subarray,
            immediately update the min_len because
            if cur_sum becomes >= k at the very last index
            the two while loops will not execute
            becasue we are adding the new cur_sum in the last line
            and the for loop ends when the last element is added
            '''
            if cur_sum >= k:
                min_len = min(min_len, r + 1)

            '''
            check if there is valid subarry, 
            if so try to minimize the window
            by removing elements from the back 
            and checking if the sum is still > k
            '''
            while increasing_deque and cur_sum - increasing_deque[0][0] >= k:
                min_len = min(min_len, r - increasing_deque.popleft()[1])
            
            # check if the deque is in monitonic increasing order
            # otherwise, pop the frontmost val 
            while increasing_deque and increasing_deque[-1][0] > cur_sum:
                increasing_deque.pop()
            
            increasing_deque.append((cur_sum, r))
        
        return min_len if min_len != float('inf') else -1