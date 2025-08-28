# # 2164 - Two Best Non-Overlapping Events
#
# Difficulty: Medium
#
# You are given a 0-indexed 2D integer array of events where events[i] =
# [startTimei, endTimei, valuei]. The ith event starts at startTimei and ends at
# endTimei, and if you attend this event, you will receive a value of valuei. You
# can choose at most two non-overlapping events to attend such that the sum of
# their values is maximized.
#
# Return this maximum sum.
#
# Note that the start time and end time is inclusive: that is, you cannot attend
# two events where one of them starts and the other ends at the same time. More
# specifically, if you attend an event with end time t, the next event must start
# at or after t + 1.
#
#
# Example 1:
#
#
# Input: events = [[1,3,2],[4,5,2],[2,4,3]] Output: 4 Explanation: Choose the
# green events, 0 and 1 for a sum of 2 + 2 = 4.
#
#
# Example 2:
#
#
# Input: events = [[1,3,2],[4,5,2],[1,5,5]] Output: 5 Explanation: Choose event 2
# for a sum of 5.
#
#
# Example 3:
#
#
# Input: events = [[1,5,3],[1,5,1],[6,6,5]] Output: 8 Explanation: Choose events 0
# and 2 for a sum of 3 + 5 = 8.
#
#
# Constraints:
#
#
# 2 <= events.length <= 105 events[i].length == 3 1 <= startTimei <= endTimei <=
# 109 1 <= valuei <= 106
#

from heapq import heappush, heappop

class Solution:
    def maxTwoEvents(self, events: List[List[int]]) -> int:
        """
        Find maximum sum of values from two non-overlapping events.
        
        Algorithm:
        1. Sort events by start time to process chronologically
        2. Use min heap to track end times and values of processed events
        3. For each event, find best non-overlapping previous event to pair with
        
        Args:
            events: List of [start_time, end_time, value] events
            
        Returns:
            Maximum possible sum of values from two non-overlapping events
        """
        
        # Min heap to store [end_time, value] pairs of processed events
        heap = []

        # Sort events by start time to process chronologically
        # This ensures we can properly track max values of previous non-overlapping events
        events.sort(key=lambda x: [x[0]])

        # Track maximum value seen among processed non-overlapping events
        max_val = 0
        # Track maximum sum possible from any two non-overlapping events
        max_sum = 0

        # Process each event in chronological order
        for start, end, val in events:
            # Remove all events that end before current event starts
            # These are potential candidates to pair with current event
            while heap and heap[0][0] < start:
                ending, value = heappop(heap)
                # Update max value seen among non-overlapping events
                max_val = max(max_val, value)
            
            # Try pairing current event with best previous non-overlapping event
            # Also considers taking just the current event alone
            max_sum = max(max_sum, max_val + val)
            
            # Add current event to heap for future pairing
            # Store end time first for min heap ordering
            heappush(heap, [end, val])
    
        return max_sum

"""
Time Complexity: O(n log n)
- Sorting events: O(n log n)
- Heap operations: O(log n) per event

Space Complexity: O(n)
- Heap can store up to n events

Example:
events = [[1,3,2], [2,4,3], [3,5,4]]
1. Process [1,3,2]: max_val = 0, max_sum = 2
2. Process [2,4,3]: max_val = 2, max_sum = 5
3. Process [3,5,4]: max_val = 3, max_sum = 7
"""