# # 252 - Meeting Rooms
#
# Difficulty: Easy
#
# Given an array of meeting time intervals where intervals[i] = [starti, endi],
# determine if a person could attend all meetings.
#
#
# Example 1: Input: intervals = [[0,30],[5,10],[15,20]] Output: false Example 2:
# Input: intervals = [[7,10],[2,4]] Output: true
#
#
# Constraints:
#
#
# 0 <= intervals.length <= 104 intervals[i].length == 2 0 <= starti < endi <= 106
#

from typing import List

class Solution:
    def canAttendMeetings(self, intervals: List[List[int]]) -> bool:
        # Sort intervals by start time for sequential comparison
        intervals.sort(key=lambda x: x[0])

        # Check each pair of adjacent meetings
        for i in range(1, len(intervals)):
            # Extract current start and previous end times
            start = intervals[i][0]      # Current meeting start
            prev_end = intervals[i-1][1]  # Previous meeting end
            
            # Check for overlap
            # If current meeting starts before previous ends
            if start < prev_end:
                return False  # Overlap found
        
        # No overlaps found
        return True

# Test cases:
# [[0,30],[5,10],[15,20]] -> False
# [[7,10],[2,4]] -> True
# [[1,5],[8,9]] -> True