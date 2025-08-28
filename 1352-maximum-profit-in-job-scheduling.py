# # 1352 - Maximum Profit in Job Scheduling
#
# Difficulty: Hard
#
# We have n jobs, where every job is scheduled to be done from startTime[i] to
# endTime[i], obtaining a profit of profit[i].
#
# You're given the startTime, endTime and profit arrays, return the maximum profit
# you can take such that there are no two jobs in the subset with overlapping time
# range.
#
# If you choose a job that ends at time X you will be able to start another job
# that starts at time X.
#
#
# Example 1:
#
#
#
#
# Input: startTime = [1,2,3,3], endTime = [3,4,5,6], profit = [50,10,40,70]
# Output: 120 Explanation: The subset chosen is the first and fourth job. Time
# range [1-3]+[3-6] , we get profit of 120 = 50 + 70.
#
#
# Example 2:
#
#
#
#
# Input: startTime = [1,2,3,4,6], endTime = [3,5,10,6,9], profit =
# [20,20,100,70,60] Output: 150 Explanation: The subset chosen is the first,
# fourth and fifth job. Profit obtained 150 = 20 + 70 + 60.
#
#
# Example 3:
#
#
#
#
# Input: startTime = [1,1,1], endTime = [2,3,4], profit = [5,6,4] Output: 6
#
#
#
# Constraints:
#
#
# 1 <= startTime.length == endTime.length == profit.length <= 5 * 104 1 <=
# startTime[i] < endTime[i] <= 109 1 <= profit[i] <= 104
#

from typing import List

class Solution:
    def jobScheduling(self, startTime: List[int], endTime: List[int], profit: List[int]) -> int:
        
        N = len(profit)  # Number of jobs

        jobs = []  # List to store (startTime, endTime, profit) for each job

        # Step 1: Create a list of jobs with their corresponding 
        # start times, end times, and profits
        for i in range(N):
            jobs.append((startTime[i], endTime[i], profit[i]))
        
        # Step 2: Sort jobs by their end times (to process in increasing order)
        # Sorting by endTime ensures we correctly find compatible jobs efficiently
        jobs.sort(key=lambda x: x[1])  

        # Step 3: Binary search helper function to find last non-conflicting job
        def findLastCompatibleSlot(job_start):
            left, right = 0, N - 1

            while left <= right:
                mid = (left + right) // 2

                # If the end time of mid job is <= current job's start time, it is valid
                if jobs[mid][1] <= job_start:
                    left = mid + 1  # Move right to find the latest valid job
                
                else:
                    right = mid - 1  # Move left to continue searching
            
            return right  # Returns index of last compatible job (-1 if none found)

        # Step 4: Initialize DP array to store the maximum profit up to each job
        dp = [0] * N

        # Step 5: Compute maximum profit using dynamic programming
        for i in range(N):

            # Find last non-overlapping job index `j`
            j = findLastCompatibleSlot(jobs[i][0])  

            # Option 1: Take the current job and add profit from the last compatible job
            take_profit = jobs[i][2] + (dp[j] if j >= 0 else 0)  

            # Option 2: Skip the current job and carry forward previous maximum profit
            skip_profit = dp[i - 1] if i > 0 else 0  

            # Store the best possible profit at this index
            dp[i] = max(take_profit, skip_profit)  

        # Step 6: Return the maximum profit found in the last index of DP array
        return dp[-1]
