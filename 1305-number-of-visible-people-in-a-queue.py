# # 1305 - Number of Visible People in a Queue
#
# Difficulty: Hard
#
# There are n people standing in a queue, and they numbered from 0 to n - 1 in
# left to right order. You are given an array heights of distinct integers where
# heights[i] represents the height of the ith person.
#
# A person can see another person to their right in the queue if everybody in
# between is shorter than both of them. More formally, the ith person can see the
# jth person if i < j and min(heights[i], heights[j]) > max(heights[i+1],
# heights[i+2], ..., heights[j-1]).
#
# Return an array answer of length n where answer[i] is the number of people the
# ith person can see to their right in the queue.
#
#
# Example 1:
#
#
#
#
# Input: heights = [10,6,8,5,11,9] Output: [3,1,2,1,1,0] Explanation: Person 0 can
# see person 1, 2, and 4. Person 1 can see person 2. Person 2 can see person 3 and
# 4. Person 3 can see person 4. Person 4 can see person 5. Person 5 can see no one
# since nobody is to the right of them.
#
#
# Example 2:
#
#
# Input: heights = [5,1,2,3,10] Output: [4,1,1,1,0]
#
#
#
# Constraints:
#
#
# n == heights.length 1 <= n <= 105 1 <= heights[i] <= 105 All the values of
# heights are unique.
#

class Solution:
    def canSeePersonsCount(self, heights: List[int]) -> List[int]:
        """
        Calculates the number of people each person can see to their right in a queue.

        Args:
            heights: A list of integers representing the heights of people in the queue.

        Returns:
            A list of integers where each element represents the number of people the
            corresponding person can see to their right.
        """
        stack = []  # Initialize an empty stack to store heights of people we've seen so far.
        n = len(heights)  # Get the number of people in the queue.
        res = [0] * n  # Initialize an array of zeros to store the results.  res[i] will store
                       # the number of people the i-th person can see.

        for i in reversed(range(n)):
            # Iterate through the heights array from right to left.
            # i represents the index of the current person we are considering.
            h = heights[i]  # Get the height of the current person.
            count = 0      # Initialize a counter to keep track of the number of people the
                           # current person can see.

            while stack and stack[-1] < h:
                # While the stack is not empty and the height of the person at the top of the
                # stack is less than the height of the current person:
                count += 1      # The current person can see the person at the top of the stack.
                stack.pop()    # Remove the person at the top of the stack because the current
                               # person is taller and blocks the view of anyone behind them.

            if stack:
                # If the stack is not empty after the while loop, it means there is at least one
                # person to the right of the current person who is taller than or equal to
                # the current person.  The current person can see this taller person.
                count += 1
            
            res[i] = count  # Store the number of people the current person can see in the
                           # result array.

            stack.append(h)  # Push the current person's height onto the stack.  This is
                           # important for calculating the visibility of people to the left
                           # of the current person.

        return res  # Return the array containing the number of visible people for each person.
