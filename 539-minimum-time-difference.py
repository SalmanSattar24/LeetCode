# # 539 - Minimum Time Difference
#
# Difficulty: Medium
#
# Given a list of 24-hour clock time points in "HH:MM" format, return the minimum
# minutes difference between any two time-points in the list.
#
# Example 1: Input: timePoints = ["23:59","00:00"] Output: 1 Example 2: Input:
# timePoints = ["00:00","23:59","00:00"] Output: 0
#
#
# Constraints:
#
#
# 2 <= timePoints.length <= 2 * 104 timePoints[i] is in the format "HH:MM".
#

class Solution:
    def findMinDifference(self, timePoints: List[str]) -> int:
        # Constants
        MINUTES_IN_DAY = 1440  # 24 * 60
        
        # Track seen times with boolean array
        minutes = [False] * (MINUTES_IN_DAY + 1)
        
        # Process each time
        for time in timePoints:
            # Special case for midnight
            if time == '00:00':
                if minutes[MINUTES_IN_DAY]:  # Duplicate found
                    return 0
                minutes[MINUTES_IN_DAY] = True
            else:
                # Convert HH:MM to minutes since midnight
                hours, mins = map(int, time.split(':'))
                total_minutes = (hours * 60) + mins
                
                # Check for duplicates
                if minutes[total_minutes]:
                    return 0
                minutes[total_minutes] = True
        
        # Track times for difference calculation
        min_diff = float('inf')  # Initialize to infinity
        prev_time = None        # Previous time seen
        first_time = None       # First time in sequence
        last_time = None        # Last time in sequence
        
        # Find minimum difference
        for i in range(1, MINUTES_IN_DAY + 1):
            if minutes[i]:
                # Track first time seen
                if first_time is None:
                    first_time = i
                
                # Update last time seen
                last_time = i
                
                # Calculate difference if previous exists
                if prev_time is not None:
                    min_diff = min(i - prev_time, min_diff)
                
                prev_time = i
        
        # Return minimum of:
        # 1. Minimum difference found
        # 2. Wrap around difference (through midnight)
        return min(min_diff, MINUTES_IN_DAY - (last_time - first_time))

# Test cases:
# ["23:59","00:00"] -> 1
# ["00:00","23:59","00:00"] -> 0
# ["00:00","04:00","22:00"] -> 120