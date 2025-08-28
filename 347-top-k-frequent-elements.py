# # 347 - Top K Frequent Elements
#
# Difficulty: Medium
#
# Given an integer array nums and an integer k, return the k most frequent
# elements. You may return the answer in any order.
#
#
# Example 1:
#
#
# Input: nums = [1,1,1,2,2,3], k = 2
#
# Output: [1,2]
#
#
# Example 2:
#
#
# Input: nums = [1], k = 1
#
# Output: [1]
#
#
# Example 3:
#
#
# Input: nums = [1,2,1,2,1,2,3,1,3,2], k = 2
#
# Output: [1,2]
#
#
#
# Constraints:
#
#
# 1 <= nums.length <= 105 -104 <= nums[i] <= 104 k is in the range [1, the number
# of unique elements in the array]. It is guaranteed that the answer is unique.
#
#
#
# Follow up: Your algorithm's time complexity must be better than O(n log n),
# where n is the array's size.

from collections import Counter
from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Step 1: Count the frequency of each unique number in the list
        nums_counter = Counter(nums)  # Returns a dict-like object with num: frequency

        # Step 2: Create a list of empty buckets to group numbers by their frequency
        # Index i in 'bucket' will hold a list of numbers that appear i times
        bucket = [[] for _ in range(len(nums) + 1)]  # Max frequency could be len(nums)

        # Step 3: Fill the buckets based on frequency
        for num, freq in nums_counter.items():
            bucket[freq].append(num)  # Append the number to the bucket at index 'freq'

        # Step 4: Collect the top k frequent elements starting from the highest frequency
        res = []

        # Iterate backwards through the bucket list to start with the highest frequencies
        for i in reversed(range(len(bucket))):
            for num in bucket[i]:
                res.append(num)  # Add number to result
                if len(res) == k:  # Stop when we've collected k elements
                    return res
