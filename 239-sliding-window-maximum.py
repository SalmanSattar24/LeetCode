# # 239 - Sliding Window Maximum
#
# Difficulty: Hard
#
# You are given an array of integers nums, there is a sliding window of size k
# which is moving from the very left of the array to the very right. You can only
# see the k numbers in the window. Each time the sliding window moves right by one
# position.
#
# Return the max sliding window.
#
#
# Example 1:
#
#
# Input: nums = [1,3,-1,-3,5,3,6,7], k = 3 Output: [3,3,5,5,6,7] Explanation:
# Window position                Max ---------------               ----- [1  3
# -1] -3  5  3  6  7       3 1 [3  -1  -3] 5  3  6  7       3 1  3 [-1  -3  5] 3
# 6  7       5 1  3  -1 [-3  5  3] 6  7       5 1  3  -1  -3 [5  3  6] 7       6 1
# 3  -1  -3  5 [3  6  7]      7
#
#
# Example 2:
#
#
# Input: nums = [1], k = 1 Output: [1]
#
#
#
# Constraints:
#
#
# 1 <= nums.length <= 105 -104 <= nums[i] <= 104 1 <= k <= nums.length
#

from collections import deque

class Solution:
    """
    Time Complexity: O(n)
        - Each element of 'nums' is processed by the 'index' (right) pointer exactly once.
        - Each element is added to the 'monotonic_decreasing_deque' once.
        - Each element is removed from the 'monotonic_decreasing_deque' at most twice:
            1. Once from the back (`pop()`) if a larger element comes into the window,
               making it a non-candidate for future maximums.
            2. Once from the front (`popleft()`) if its index falls out of the current window.
        - Deque operations (append, pop, popleft, accessing ends) are all O(1) on average.
        - Therefore, the total time spent across all operations is directly proportional
          to the number of elements 'n', resulting in O(n) time complexity.

    Space Complexity: O(k)
        - The 'monotonic_decreasing_deque' stores indices of elements. In the worst-case scenario
          (e.g., a strictly decreasing array within the window), the deque could hold up to 'k'
          elements (indices).
        - The 'results' list stores the maximums for each window. Its size will be (n - k + 1).
          While technically O(n), if the problem statement implies *extra* space, then the deque
          dominates, giving O(k) as the auxiliary space. For general complexity, it's often
          considered O(n) for the output array. We'll specify O(k) for the auxiliary space of the deque.
    """
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # This deque will store indices of elements, not the elements themselves.
        # It maintains a property: elements at these indices in 'nums' will be in
        # monotonically decreasing order from front to back.
        # The element at monotonic_decreasing_deque[0] will always be the index
        # of the maximum element in the current valid window.
        monotonic_decreasing_deque = deque() 
        
        # This list will store the maximum value found for each complete sliding window.
        results = []

        # Iterate through the input array 'nums' using 'index' as the right pointer
        # of our sliding window.
        for index in range(len(nums)):
            # 1. Remove indices from the front of the deque if they are outside the current window.
            # The 'out_of_window_boundary' is the index of the element just before the
            # current window's start. If the oldest index in our deque (monotonic_decreasing_deque[0])
            # is less than or equal to this boundary, it means that element is no longer
            # part of the current 'k'-sized window.
            out_of_window_boundary = index - k 
            if monotonic_decreasing_deque and monotonic_decreasing_deque[0] <= out_of_window_boundary:
                monotonic_decreasing_deque.popleft()

            # 2. Maintain the monotonic decreasing property of the deque.
            # Remove indices from the back of the deque whose corresponding values in 'nums'
            # are less than or equal to the current number (nums[index]).
            # These older, smaller elements are no longer candidates for the maximum
            # because 'nums[index]' is larger (or equal) and is newer, meaning it will stay
            # in the window longer.
            while monotonic_decreasing_deque and nums[index] >= nums[monotonic_decreasing_deque[-1]]:
                monotonic_decreasing_deque.pop()
            
            # 3. Add the current element's index to the back of the deque.
            # It's now a candidate for being a maximum within the window.
            monotonic_decreasing_deque.append(index)

            # 4. Once the window has fully formed (i.e., we have processed at least 'k' elements),
            # we can start recording the maximums.
            # The condition `index >= k - 1` checks if the current window has reached size 'k'.
            # For example, if k=3, the first full window ends at index 2 (indices 0, 1, 2).
            if index >= k - 1:
                # The maximum element in the current window is always represented by the
                # index at the front of the deque (monotonic_decreasing_deque[0]).
                results.append(nums[monotonic_decreasing_deque[0]])
        
        # Return the list of maximums for each sliding window.
        return list(results)