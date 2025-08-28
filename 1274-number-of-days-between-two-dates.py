# # 1274 - Number of Days Between Two Dates
#
# Difficulty: Easy
#
# Write a program to count the number of days between two dates.
#
# The two dates are given as strings, their format is YYYY-MM-DD as shown in the
# examples.
#
#
# Example 1: Input: date1 = "2019-06-29", date2 = "2019-06-30" Output: 1 Example
# 2: Input: date1 = "2020-01-15", date2 = "2019-12-31" Output: 15
#
#
# Constraints:
#
#
# The given dates are valid dates between the years 1971 and 2100.
#

class Solution:
    """
    Solves the Number of Days Between Two Dates problem by calculating the
    total number of days for each date from a fixed point in time (an "epoch")
    and then finding the difference.
    """
    def daysBetweenDates(self, date1: str, date2: str) -> int:

        def isLeap(year: int) -> bool:
            """
            Checks if a given year is a leap year using camelCase naming.
            A year is a leap year if it is divisible by 4, except for end-of-century
            years, which must be divisible by 400.
            """
            return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

        def daysFromEpoch(date_string: str) -> int:
            """
            Calculates the total number of days from a fixed epoch (1971-01-01)
            to the given date string. Uses camelCase naming.
            """
            # Unpack the date string into integer components.
            year, month, day = map(int, date_string.split('-'))
            
            total_days = 0
            
            # --- Step 1: Add days for all the full years that have passed. ---
            # Loop from the epoch year up to (but not including) the target year.
            for this_year in range(1971, year):
                total_days += 366 if isLeap(this_year) else 365
            
            # --- Step 2: Add days for all the full months in the current year. ---
            # Create a list of days for each month (index 0 is a placeholder).
            days_in_month = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
            
            # If the current target year is a leap year, update February to have 29 days.
            if isLeap(year):
                days_in_month[2] = 29
            
            # Add the days from all the full months that have passed this year.
            for this_month in range(1, month):
                total_days += days_in_month[this_month]
            
            # --- Step 3: Add the remaining days from the current month. ---
            total_days += day
            
            return total_days

        # Calculate the total days from the epoch for each date.
        total_days_for_date1 = daysFromEpoch(date1)
        total_days_for_date2 = daysFromEpoch(date2)
        
        # The difference between the two dates is the absolute difference
        # of their day counts from the epoch.
        return abs(total_days_for_date1 - total_days_for_date2)