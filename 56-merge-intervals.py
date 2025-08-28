# # 56 - Merge Intervals
#
# Difficulty: Medium
#
# Given an array of intervals where intervals[i] = [starti, endi], merge all
# overlapping intervals, and return an array of the non-overlapping intervals that
# cover all the intervals in the input.
#
#
# Example 1:
#
#
# Input: intervals = [[1,3],[2,6],[8,10],[15,18]] Output: [[1,6],[8,10],[15,18]]
# Explanation: Since intervals [1,3] and [2,6] overlap, merge them into [1,6].
#
#
# Example 2:
#
#
# Input: intervals = [[1,4],[4,5]] Output: [[1,5]] Explanation: Intervals [1,4]
# and [4,5] are considered overlapping.
#
#
#
# Constraints:
#
#
# 1 <= intervals.length <= 104 intervals[i].length == 2 0 <= starti <= endi <= 104
#

from typing import List

class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        """
        Merges overlapping intervals in a list of intervals.

        Given a collection of intervals, this function merges all overlapping
        intervals and returns a new list of non-overlapping intervals that
        cover all the input intervals.

        Args:
            intervals: A list of lists, where each inner list [start, end]
                       represents an interval.

        Returns:
            A list of lists representing the merged, non-overlapping intervals.
        """

        # --- Handle Edge Case: Empty or Single Interval ---
        # If there are no intervals or only one interval, no merging is needed.
        # The original list (or an empty list) can be returned directly.
        # Note: The current code handles this implicitly by the loop structure,
        # but an explicit check could be added for clarity or minor optimization if `intervals[0]` access was risky.
        # For instance, `if not intervals: return []`
        if not intervals:
            return []


        # --- Step 1: Sort the Intervals ---
        # Sort the intervals based on their start times (the first element of each interval).
        # This is a crucial step because it allows us to process intervals in an order
        # that makes it easy to detect and merge overlaps. If interval A starts before
        # interval B, we can check for overlap. If B starts after A ends, they can't overlap.
        intervals.sort(key=lambda x: x[0])
        # Example: [[1,4],[0,4]] becomes [[0,4],[1,4]]
        # Example: [[1,4],[0,2],[3,5]] becomes [[0,2],[1,4],[3,5]]

        # --- Step 2: Initialize the Result List ---
        # 'result' will store the merged intervals.
        # Initialize 'result' with the first interval from the sorted list.
        # This first interval is the starting point for our merging process.
        # We will compare subsequent intervals to the last interval added to 'result'.
        result = [intervals[0]] # Add the first interval as a starting point.

        # --- Step 3: Iterate and Merge ---
        # Iterate through the sorted intervals, starting from the second interval (index 1),
        # as the first one is already in 'result'.
        for current_start, current_end in intervals[1:]:
            # Get the end time of the last interval added to the 'result' list.
            # This is the interval we are currently trying to merge with, or see if
            # the 'current_interval' overlaps with.
            prev_end = result[-1][1] # `result[-1]` gives the last interval in 'result'.

            # --- Check for Overlap ---
            # An overlap occurs if the start time of the 'current_interval' (`current_start`)
            # is less than or equal to the end time of the last merged interval (`prev_end`).
            if current_start <= prev_end:
                # If there is an overlap:
                # Merge the 'current_interval' with the last interval in 'result'.
                # The new end time for the merged interval in 'result' will be the
                # maximum of its current end time (`prev_end`) and the end time of the
                # 'current_interval' (`current_end`).
                # This ensures the merged interval covers both original intervals.
                result[-1][1] = max(prev_end, current_end)
            else:
                # If there is no overlap:
                # The 'current_interval' does not overlap with the last interval in 'result'.
                # This means the 'current_interval' starts a new non-overlapping segment.
                # Add the 'current_interval' as a new interval to the 'result' list.
                result.append([current_start, current_end])

        # After iterating through all intervals, 'result' will contain the merged,
        # non-overlapping intervals.
        return result

# Algorithm Explanation:
# 1. Sort: Sort the input list of intervals based on their start times. This is the
#    most critical step, as it allows sequential processing for merging.
# 2. Initialize Result: Create a new list `result` and add the first interval from
#    the sorted list to it.
# 3. Iterate and Merge:
#    a. Iterate through the remaining sorted intervals, starting from the second one.
#    b. For each `current_interval = [current_start, current_end]`:
#       i. Let `last_merged_interval = result[-1]` (the last interval in `result`).
#          Let `prev_end = last_merged_interval[1]`.
#      ii. Check for overlap: If `current_start <= prev_end`.
#          - If they overlap: Update `last_merged_interval`'s end time to
#            `max(prev_end, current_end)`. This effectively extends the
#            `last_merged_interval` to include the `current_interval`.
#          - If they don't overlap: Add `current_interval` to the `result` list
#            as a new, separate merged interval.
# 4. Return `result`.

# Example:
# Input: intervals = [[1,3],[2,6],[8,10],[15,18]]
# 1. Sorted: [[1,3],[2,6],[8,10],[15,18]] (already sorted by start time)
# 2. Initialize: result = [[1,3]]

# 3. Iterate:
#    a. current_interval = [2,6] (start=2, end=6)
#       prev_end = result[-1][1] = 3
#       Check overlap: 2 <= 3 (True) -> Overlap!
#       result[-1][1] = max(3, 6) = 6.
#       result = [[1,6]]

#    b. current_interval = [8,10] (start=8, end=10)
#       prev_end = result[-1][1] = 6
#       Check overlap: 8 <= 6 (False) -> No overlap.
#       result.append([8,10]).
#       result = [[1,6], [8,10]]

#    c. current_interval = [15,18] (start=15, end=18)
#       prev_end = result[-1][1] = 10
#       Check overlap: 15 <= 10 (False) -> No overlap.
#       result.append([15,18]).
#       result = [[1,6], [8,10], [15,18]]

# 4. Return: [[1,6], [8,10], [15,18]]

# Edge cases:
# 1. `intervals = []`: Returns `[]` (Correct, handled by initial check `if not intervals`).
# 2. `intervals = [[1,4]]`: `result` initialized to `[[1,4]]`. Loop doesn't run. Returns `[[1,4]]` (Correct).
# 3. `intervals = [[1,4],[4,5]]`:
#    Sorted: [[1,4],[4,5]]
#    result = [[1,4]]
#    current=[4,5], prev_end=4. 4 <= 4 (True). result[-1][1] = max(4,5)=5. result = [[1,5]].
#    Returns [[1,5]] (Correct).
# 4. `intervals = [[1,5],[2,3]]`:
#    Sorted: [[1,5],[2,3]]
#    result = [[1,5]]
#    current=[2,3], prev_end=5. 2 <= 5 (True). result[-1][1] = max(5,3)=5. result = [[1,5]].
#    Returns [[1,5]] (Correct).

# Time complexity:
# - Sorting the intervals: O(N log N), where N is the number of intervals.
# - Iterating through the sorted intervals: O(N).
# - Total: O(N log N) dominated by the sort.

# Space complexity:
# - If sorting is done in-place (like Python's Timsort often is for lists of lists
#   if no extra key structures are large), the primary extra space is for the `result` list.
# - In the worst case (no intervals merge), `result` will store all N intervals: O(N).
# - In the best case (all intervals merge into one), `result` stores 1 interval: O(1).
# - So, typically O(N) for the output. If considering space used by sorting algorithms that are not in-place, it could also be O(N) or O(log N).
