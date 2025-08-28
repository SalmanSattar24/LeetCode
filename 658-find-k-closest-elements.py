# # 658 - Find K Closest Elements
#
# Difficulty: Medium
#
# Given a sorted integer array arr, two integers k and x, return the k closest
# integers to x in the array. The result should also be sorted in ascending order.
#
# An integer a is closer to x than an integer b if:
#
#
# |a - x| < |b - x|, or |a - x| == |b - x| and a < b
#
#
#
# Example 1:
#
#
# Input: arr = [1,2,3,4,5], k = 4, x = 3
#
# Output: [1,2,3,4]
#
#
# Example 2:
#
#
# Input: arr = [1,1,2,3,4,5], k = 4, x = -1
#
# Output: [1,1,2,3]
#
#
#
# Constraints:
#
#
# 1 <= k <= arr.length 1 <= arr.length <= 104 arr is sorted in ascending order.
# -104 <= arr[i], x <= 104
#

import bisect
from typing import List

class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        """
        Time Complexity: O(logN + K)
        - O(logN) for the initial binary search to find an approximate starting point.
        - O(K) for the two-pointer expansion to gather the k elements.

        Space Complexity: O(K)
        - For the output list that stores the k closest elements.
        """

        # --- Part 1: Binary Search to find a potential starting point ---
        # The goal of this first while loop is to find an index 'initial_left_bound' such that
        # arr[initial_left_bound] is the first element in the array that is greater than or equal to 'x'.
        # This is conceptually similar to what `bisect_left(arr, x)` does.

        search_low, search_high = 0, len(arr) - 1 # Pointers for the binary search range
        while search_low < search_high:
            mid_idx = (search_low + search_high) // 2 # Calculate the middle index
            if arr[mid_idx] < x:
                # If the middle element is less than 'x', it means 'x' must be
                # to the right of `mid_idx`. So, we move 'search_low' to `mid_idx + 1`.
                search_low = mid_idx + 1
            else:
                # If arr[mid_idx] >= x, it means `mid_idx` could be our target index (the first
                # element >= x), or 'x' could be to the left of `mid_idx`.
                # So, we set 'search_high' to `mid_idx` to search in the left half including `mid_idx`.
                search_high = mid_idx
        # After this loop, 'search_low' (which is equal to 'search_high') will be the index of the
        # first element in `arr` that is greater than or equal to `x`.
        # If 'x' is greater than all elements, 'search_low' will be `len(arr)`.
        # This 'search_low' serves as a good initial guess for one of the k closest elements,
        # or an element very close to the center of our k-sized window.
        initial_left_bound = search_low


        # --- Part 2: Two Pointers to expand and refine the window ---
        # Now, we initialize two pointers, `window_left` and `window_right`, to effectively create a
        # window that will ultimately contain our `k` closest elements.

        # 'window_left' is set to `initial_left_bound - 1` (the element just before our initial binary search result).
        # 'window_right' is set to our initial binary search result (`initial_left_bound`).
        # This sets up a window where `arr[window_left]` and `arr[window_right]` are the elements closest to `x`
        # found so far, straddling `x`.
        window_left, window_right = initial_left_bound - 1, initial_left_bound

        # We continue expanding this window until it contains exactly 'k' elements.
        # The current number of elements in the window is `window_right - window_left - 1`.
        while (window_right - window_left - 1) < k:
            # Check edge cases first:
            # 1. If 'window_left' goes out of bounds (becomes less than 0), we can only expand to the right.
            if window_left < 0:
                window_right += 1
            # 2. If 'window_right' goes out of bounds (becomes greater than or equal to len(arr)),
            #    we can only expand to the left.
            elif window_right >= len(arr):
                window_left -= 1
            # 3. If both pointers are within bounds, we compare the distances:
            #    We want to include the element that is closer to 'x'.
            #    If distances are equal, choose the smaller number (which is `arr[window_left]`).
            elif abs(arr[window_left] - x) <= abs(arr[window_right] - x):
                # If arr[window_left] is closer to x (or equally close but smaller value),
                # we include it by moving 'window_left' one step to the left.
                window_left -= 1
            else:
                # Otherwise, arr[window_right] is closer, so we include it by moving 'window_right'
                # one step to the right.
                window_right += 1

        # --- Part 3: Return the final window ---
        # Once the loop finishes, the window `arr[window_left + 1 : window_right]` will contain exactly
        # 'k' elements. Because `arr` was sorted initially, this slice will also
        # be sorted in ascending order, satisfying the problem's requirement.
        return arr[window_left + 1 : window_right]