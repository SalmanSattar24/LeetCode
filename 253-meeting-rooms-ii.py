# # 253 - Meeting Rooms II
#
# Difficulty: Medium
#
# Given an array of meeting time intervals intervals where intervals[i] = [starti,
# endi], return the minimum number of conference rooms required.
#
#
# Example 1: Input: intervals = [[0,30],[5,10],[15,20]] Output: 2 Example 2:
# Input: intervals = [[7,10],[2,4]] Output: 1
#
#
# Constraints:
#
#
# 1 <= intervals.length <= 104 0 <= starti < endi <= 106
#

from typing import List
from heapq import heappush, heappop

class Solution:
    def minMeetingRooms(self, intervals: List[List[int]]) -> int:
        # Initialize tracking variables
        meeting_rooms = []     # Min heap of room end times
        max_rooms = 0         # Track maximum rooms needed
        
        # Sort by start time for sequential processing
        intervals.sort(key=lambda x: x[0])
        
        # Process each meeting interval
        for start, end in intervals:
            # Case 1: Need new room
            # - All rooms are available OR
            # - Earliest end time > current start
            if not meeting_rooms or meeting_rooms[0] > start:
                # Add new room
                heappush(meeting_rooms, end)  
                
                # Calculate the new max rooms (if that is the case)
                max_rooms = max(max_rooms, len(meeting_rooms)) 
            
            # Case 2: Can reuse room
            else:
                heappop(meeting_rooms)      # Remove earliest ending
                heappush(meeting_rooms, end) # Update with new end
        
        return max_rooms

# Test cases:
# [[0,30],[5,10],[15,20]] -> 2
# [[7,10],[2,4]] -> 1
# [[1,5],[8,9],[8,9]] -> 2