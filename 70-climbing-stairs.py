# # 70 - Climbing Stairs
#
# Difficulty: Easy
#
# You are climbing a staircase. It takes n steps to reach the top.
#
# Each time you can either climb 1 or 2 steps. In how many distinct ways can you
# climb to the top?
#
#
# Example 1:
#
#
# Input: n = 2 Output: 2 Explanation: There are two ways to climb to the top.
# 1. 1 step + 1 step
# 2. 2 steps
#
#
# Example 2:
#
#
# Input: n = 3 Output: 3 Explanation: There are three ways to climb to the top.
# 1. 1 step + 1 step + 1 step
# 2. 1 step + 2 steps
# 3. 2 steps + 1 step
#
#
#
# Constraints:
#
#
# 1 <= n <= 45
#

class Solution:
    def climbStairs(self, n: int) -> int:
        """
        Calculates the number of distinct ways to climb to the top of a staircase of n steps.
        You can either take 1 or 2 steps at a time.

        This problem is a classic example of dynamic programming, specifically
        related to the Fibonacci sequence. The number of ways to reach step 'n'
        is the sum of the ways to reach step 'n-1' (by taking 1 step from there)
        and the ways to reach step 'n-2' (by taking 2 steps from there).

        Let dp[i] be the number of ways to reach step i.
        dp[i] = dp[i-1] + dp[i-2]

        Base cases:
        dp[1] = 1 (Only one way to reach step 1: take 1 step)
        dp[2] = 2 (Two ways to reach step 2: take 1+1 steps or take 2 steps)

        We can solve this iteratively using only two variables to store the
        previous two results, optimizing space complexity from O(n) to O(1).

        Args:
            n: The number of steps in the staircase.

        Returns:
            The total number of distinct ways to climb to the top.
        """

        # Base case: If there is only 1 step, there is only 1 way to climb it (take 1 step).
        if n == 1:
            return 1

        # Base case: If there are 2 steps, there are 2 ways to climb it (1+1 steps or 2 steps).
        elif n == 2:
            return 2

        # Initialize variables to store the number of ways to reach the previous two steps.
        # We start from step 3, so we need the results for step 1 and step 2.
        # 'one_step_before' stores the number of ways to reach the step just before the current step (i-1).
        # Initially, this is the number of ways to reach step 2, which is 2.
        one_step_before = 2

        # 'two_step_before' stores the number of ways to reach the step two steps before the current step (i-2).
        # Initially, this is the number of ways to reach step 1, which is 1.
        two_step_before = 1

        # Iterate from the 3rd step up to the nth step.
        # We've already handled the base cases for n=1 and n=2.
        for i in range(3, n + 1):
            # The number of ways to reach the current step 'i' is the sum of:
            # 1. The number of ways to reach step 'i-1' (and then take 1 step).
            # 2. The number of ways to reach step 'i-2' (and then take 2 steps).
            this_step = one_step_before + two_step_before

            # Update the variables for the next iteration.
            # The number of ways to reach the next step (i+1) will depend on
            # the number of ways to reach the current step 'i' and the step 'i-1'.

            # The previous 'one_step_before' (ways to reach i-1) now becomes
            # the 'two_step_before' for the next step (ways to reach (i+1)-2 = i-1).
            two_step_before = one_step_before

            # The number of ways to reach the current step 'i' ('this_step') becomes
            # the 'one_step_before' for the next step (ways to reach (i+1)-1 = i).
            one_step_before = this_step


        # After the loop finishes, 'this_step' will hold the number of ways to reach step 'n'.
        return this_step

