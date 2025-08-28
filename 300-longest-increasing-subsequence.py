# # 300 - Longest Increasing Subsequence
#
# Difficulty: Medium
#
# Given an integer array nums, return the length of the longest strictly
# increasing subsequence.
#
#
# Example 1:
#
#
# Input: nums = [10,9,2,5,3,7,101,18] Output: 4 Explanation: The longest
# increasing subsequence is [2,3,7,101], therefore the length is 4.
#
#
# Example 2:
#
#
# Input: nums = [0,1,0,3,2,3] Output: 4
#
#
# Example 3:
#
#
# Input: nums = [7,7,7,7,7,7,7] Output: 1
#
#
#
# Constraints:
#
#
# 1 <= nums.length <= 2500 -104 <= nums[i] <= 104
#
#
#
# Follow up: Can you come up with an algorithm that runs in O(n log(n)) time
# complexity?

from typing import List
from bisect import bisect_left # Import bisect_left for the O(n log n) solution

class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        """
        Finds the length of the longest strictly increasing subsequence in a given list of integers.

        An increasing subsequence is a sequence of numbers from the original list that are
        in increasing order, and they need not be contiguous.

        This method presents two approaches:
        1. Dynamic Programming (O(n^2) time complexity, O(n) space complexity) - Commented out.
        2. Optimized approach using binary search (O(n log n) time complexity, O(n) space complexity).

        Args:
            nums (List[int]): A list of integers.

        Returns:
            int: The length of the longest increasing subsequence.
        """

        # --- Approach 1: Dynamic Programming (O(n^2) time, O(n) space) ---
        # This approach is commented out but provided for understanding.

        # # Handle the edge case where the input list is empty.
        # if not nums:
        #     return 0

        # # 'dp' is a list where dp[i] will store the length of the longest
        # # increasing subsequence that ends with the element nums[i].
        # # Initialize all dp values to 1, because each element itself is an
        # # increasing subsequence of length 1.
        # dp = [1] * len(nums)

        # # Iterate through the array starting from the second element (index 1).
        # # 'i' is the index of the current element we are considering as the
        # # potential end of an increasing subsequence.
        # for i in range(1, len(nums)):
        #     # For each nums[i], iterate through all previous elements (nums[j] where j < i).
        #     for j in range(i):
        #         # If the current element nums[i] is greater than a previous element nums[j],
        #         # it means nums[i] can extend the increasing subsequence ending at nums[j].
        #         if nums[i] > nums[j]:
        #             # The new length for the LIS ending at nums[i] would be 1 (for nums[i] itself)
        #             # plus the length of the LIS ending at nums[j] (which is dp[j]).
        #             # We take the maximum of the current dp[i] and this new potential length.
        #             dp[i] = max(dp[i], 1 + dp[j])

        # # The length of the longest increasing subsequence in the entire array
        # # is the maximum value in the 'dp' array.
        # # This is because dp[i] stores the LIS ending at nums[i], and the overall LIS
        # # can end at any element.
        # return max(dp) if dp else 0 # Added 'if dp else 0' for robustness 
        # if nums was empty and dp was initialized differently.

        # --- Approach 2: Optimized using Binary Search (Patience Sorting variant) ---
        # (O(n log n) time, O(n) space)
        # This is the active solution.

        # Handle the edge case where the input list is empty.
        # If there are no numbers, the longest increasing subsequence has length 0.
        if not nums:
            return 0

        # 'sub' is a list that will store the smallest ending element of all
        # increasing subsequences of a certain length.
        # More precisely, sub[i] will be the smallest ending element of an
        # increasing subsequence of length i+1.
        # This list 'sub' is always kept sorted.
        # The length of 'sub' at any point represents the length of the LIS found so far
        # using the elements processed up to that point, but 'sub' itself is NOT necessarily
        # the LIS itself, rather a "candidate" sequence that helps determine the length.
        sub = []

        # Iterate through each number 'num' in the input list 'nums'.
        for num in nums:
            # `bisect_left(sub, num)` finds the insertion point for 'num' in the sorted list 'sub'
            # to maintain sort order. It returns an index 'pos' such that all sub[j] for j < pos
            # have sub[j] < num, and all sub[j] for j >= pos have sub[j] >= num.
            # Essentially, it finds the first element in 'sub' that is greater than or equal to 'num'.
            pos = bisect_left(sub, num)

            # If 'pos' is equal to the current length of 'sub', it means 'num' is greater
            # than all elements currently in 'sub'.
            # This implies that 'num' can extend the longest increasing subsequence found so far
            # by one element.
            if pos == len(sub):
                # Append 'num' to 'sub'. This increases the length of our candidate LIS.
                sub.append(num)
            else:
                # If 'pos' is less than the length of 'sub', it means there is an element
                # `sub[pos]` such that `sub[pos] >= num`.
                # We replace `sub[pos]` with `num`.
                # Why? Because 'num' can start an increasing subsequence of the same length
                # as the one ending with `sub[pos]`, but 'num' is smaller or equal.
                # This makes 'num' a better candidate for ending an increasing subsequence
                # of length `pos + 1` because a smaller ending element allows more possibilities
                # for future elements to extend it.
                # This step is key to maintaining the property that `sub[i]` is the smallest
                # ending element of an increasing subsequence of length `i+1`.
                sub[pos] = num

        # After iterating through all numbers, the length of the 'sub' list
        # is the length of the longest increasing subsequence.
        # This is because 'sub' effectively tracks the smallest tail for all
        # possible LIS lengths. Each time we can extend the LIS (num > all tails),
        # len(sub) grows. Each time we find a smaller number to achieve an existing
        # LIS length, we update that tail in 'sub'.
        return len(sub)

# Algorithm Explanation (O(n log n) solution):
# 1. Initialize an empty list called `sub`. This list will not store the LIS itself,
#    but rather it will maintain, for each possible length `l`, the smallest ending
#    element of an increasing subsequence of that length `l`. `sub` is always sorted.
# 2. Iterate through each `num` in the input `nums`:
#    a. Perform a binary search (`bisect_left`) on `sub` to find the smallest element
#       that is greater than or equal to `num`. Let its index be `pos`.
#    b. If `num` is greater than all elements in `sub` (i.e., `pos == len(sub)`),
#       it means `num` can extend the longest increasing subsequence found so far.
#       Append `num` to `sub`. The length of the LIS effectively increases by 1.
#    c. If `num` is not greater than all elements in `sub` (i.e., `pos < len(sub)`),
#       it means `num` can be used to form an increasing subsequence of length `pos + 1`
#       that ends with `num`. Since `num <= sub[pos]`, `num` is a better (smaller or equal)
#       ending element for an increasing subsequence of length `pos + 1` than `sub[pos]`.
#       So, update `sub[pos] = num`. This doesn't change the length of the LIS found so far,
#       but it potentially allows for longer subsequences later by having a smaller tail.
# 3. The final length of the `sub` list is the length of the LIS.

# Example (O(n log n) solution):
# Input: nums = [10, 9, 2, 5, 3, 7, 101, 18]
# sub = []

# 1. num = 10:
#    pos = bisect_left([], 10) = 0. pos == len(sub) (0==0). sub.append(10). sub = [10]
# 2. num = 9:
#    pos = bisect_left([10], 9) = 0. pos < len(sub). sub[0] = 9. sub = [9]
# 3. num = 2:
#    pos = bisect_left([9], 2) = 0. pos < len(sub). sub[0] = 2. sub = [2]
# 4. num = 5:
#    pos = bisect_left([2], 5) = 1. pos == len(sub) (1==1). sub.append(5). sub = [2, 5]
# 5. num = 3:
#    pos = bisect_left([2, 5], 3) = 1. pos < len(sub). sub[1] = 3. sub = [2, 3]
# 6. num = 7:
#    pos = bisect_left([2, 3], 7) = 2. pos == len(sub) (2==2). sub.append(7). sub = [2, 3, 7]
# 7. num = 101:
#    pos = bisect_left([2, 3, 7], 101) = 3. pos == len(sub) (3==3). sub.append(101). sub = [2, 3, 7, 101]
# 8. num = 18:
#    pos = bisect_left([2, 3, 7, 101], 18) = 3. pos < len(sub). sub[3] = 18. sub = [2, 3, 7, 18]

# Final sub = [2, 3, 7, 18]. Length = 4.
# Output: 4 (The LIS could be [2, 3, 7, 18] or [2, 5, 7, 18] or [2, 3, 7, 101] etc.)

# Edge cases:
# 1. Empty array `nums = []`: Returns 0 (Correct).
# 2. Array with one element `nums = [5]`: sub becomes `[5]`. Returns 1 (Correct).
# 3. Already sorted array `nums = [1,2,3,4]`: sub becomes `[1,2,3,4]`. Returns 4 (Correct).
# 4. Reverse sorted array `nums = [4,3,2,1]`: sub always remains `[1]` (updated at each step). Returns 1 (Correct).

# Time complexity (O(n log n) solution):
# - The outer loop runs N times (for each element in `nums`).
# - Inside the loop, `bisect_left` performs a binary search on the `sub` list.
#   The maximum length of `sub` can be N. So, binary search takes O(log N) time.
# - Total: O(N log N).

# Space complexity (O(n log n) solution):
# - The `sub` list can store up to N elements in the worst case (e.g., if `nums` is already sorted).
# - Total: O(N).
