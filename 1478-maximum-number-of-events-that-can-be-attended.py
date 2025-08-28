# # 1478 - Maximum Number of Events That Can Be Attended
#
# Difficulty: Medium
#
# You are given an array of events where events[i] = [startDayi, endDayi]. Every
# event i starts at startDayi and ends at endDayi.
#
# You can attend an event i at any day d where startDayi <= d <= endDayi. You can
# only attend one event at any time d.
#
# Return the maximum number of events you can attend.
#
#
# Example 1:
#
#
# Input: events = [[1,2],[2,3],[3,4]] Output: 3 Explanation: You can attend all
# the three events. One way to attend them all is as shown. Attend the first event
# on day 1. Attend the second event on day 2. Attend the third event on day 3.
#
#
# Example 2:
#
#
# Input: events= [[1,2],[2,3],[3,4],[1,2]] Output: 4
#
#
#
# Constraints:
#
#
# 1 <= events.length <= 105 events[i].length == 2 1 <= startDayi <= endDayi <= 105
#

from typing import List
from heapq import heappush, heappop

class Solution:
    def maxEvents(self, events: List[List[int]]) -> int:
        """
        Given a list of events where each event is represented by [startDay, endDay],
        this function returns the maximum number of events that can be attended.
        You can attend only one event per day, and each event can be attended on
        any day within its interval [startDay, endDay].
        """

        # Step 1: Sort events primarily by their start day, secondarily by end day
        # This helps ensure we are processing events in chronological order
        events.sort(key=lambda x: (x[0], x[1]))

        day = 0             # Tracks the current day of simulation
        attended = 0        # Counts how many events have been successfully attended
        heap = []           # Min-heap to store end times of events available on the current day

        index = 0           # Index for iterating through sorted events
        N = len(events)     # Total number of events

        # Main loop: we run until we've processed all events AND exhausted the heap
        while index < N or heap:

            # If no available events in the heap, fast-forward to the start day of the next event
            if not heap:
                day = events[index][0]

            # Add to the heap all events starting on or before the current day
            # These are considered available to attend today
            while index < N and events[index][0] <= day:
                # Push the event's end day into the heap
                # Heap helps us always pick the event that ends earliest (greedy choice)
                heappush(heap, events[index][1])
                index += 1

            # Attend the event that ends the earliest (min-heap ensures this is at the top)
            if heap:
                heappop(heap)   # Remove the event from the heap (we're attending it)
                attended += 1   # Increment counter for attended events
                day += 1        # Move to the next day

            # Remove from heap any events that have already ended (i.e., expired)
            while heap and heap[0] < day:
                heappop(heap)   # Cannot attend these anymore, clean up the heap

        return attended  # Return the total number of attended events
