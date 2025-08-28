# # 3794 - Find the Minimum Amount of Time to Brew Potions
#
# Difficulty: Medium
#
# You are given two integer arrays, skill and mana, of length n and m,
# respectively.
#
# In a laboratory, n wizards must brew m potions in order. Each potion has a mana
# capacity mana[j] and must pass through all the wizards sequentially to be brewed
# properly. The time taken by the ith wizard on the jth potion is timeij =
# skill[i] * mana[j].
#
# Since the brewing process is delicate, a potion must be passed to the next
# wizard immediately after the current wizard completes their work. This means the
# timing must be synchronized so that each wizard begins working on a potion
# exactly when it arrives. ​
#
# Return the minimum amount of time required for the potions to be brewed
# properly.
#
#
# Example 1:
#
#
# Input: skill = [1,5,2,4], mana = [5,1,4,2]
#
# Output: 110
#
# Explanation:
#
#
#
#
# Potion Number Start time Wizard 0 done by Wizard 1 done by Wizard 2 done by
# Wizard 3 done by
#
#
# 0 0 5 30 40 60
#
#
# 1 52 53 58 60 64
#
#
# 2 54 58 78 86 102
#
#
# 3 86 88 98 102 110
#
#
#
#
# As an example for why wizard 0 cannot start working on the 1st potion before
# time t = 52, consider the case where the wizards started preparing the 1st
# potion at time t = 50. At time t = 58, wizard 2 is done with the 1st potion, but
# wizard 3 will still be working on the 0th potion till time t = 60.
#
#
# Example 2:
#
#
# Input: skill = [1,1,1], mana = [1,1,1]
#
# Output: 5
#
# Explanation:
#
#
# Preparation of the 0th potion begins at time t = 0, and is completed by time t =
# 3. Preparation of the 1st potion begins at time t = 1, and is completed by time
# t = 4. Preparation of the 2nd potion begins at time t = 2, and is completed by
# time t = 5.
#
#
#
# Example 3:
#
#
# Input: skill = [1,2,3,4], mana = [1,2]
#
# Output: 21
#
#
#
# Constraints:
#
#
# n == skill.length m == mana.length 1 <= n, m <= 5000 1 <= mana[i], skill[i] <=
# 5000
#

class Solution:
    def minTime(self, skill: List[int], mana: List[int]) -> int:
        """
        Calculate the minimum time required for brewing potions through a sequence of wizards.
        
        Problem: N wizards must brew M potions in order. Each potion must pass through all wizards
        sequentially. The time taken by wizard i on potion j is skill[i] * mana[j]. The brewing
        process requires perfect synchronization - a potion must be passed to the next wizard
        immediately after the current wizard completes their work.
        
        Args:
            skill (List[int]): Skill levels of the wizards (higher skill = longer processing time)
            mana (List[int]): Mana capacities of the potions (higher mana = longer processing time)
            
        Returns:
            int: Minimum total brewing time for all potions
        """
        # Number of wizards
        n = len(skill)
        
        # Initialize array to track the earliest free time for each wizard
        # f[i] represents when wizard i will be free to work on the next potion
        f = [0] * n
        
        # Process each potion sequentially
        for potion in mana:
            # Start with the first wizard's free time
            # This is when the current potion can begin brewing
            arrival = f[0]
            
            # FORWARD PASS: Calculate when the potion arrives at each wizard
            # This pass simulates the potion moving through the wizards
            for i in range(1, n):
                # For each wizard (from the second onward):
                # 1. arrival + skill[i-1] * potion: When the previous wizard finishes and passes the potion
                # 2. f[i]: When the current wizard becomes free from previous work
                # The wizard can only start when both conditions are met, so take the maximum
                arrival = max(arrival + skill[i-1] * potion, f[i])
            
            # Update the last wizard's free time after processing this potion
            # This is when the last wizard finishes with the current potion
            f[n - 1] = arrival + skill[n - 1] * potion
            
            # BACKWARD PASS: Update free times for all wizards to ensure perfect synchronization
            # This creates an optimal schedule where potions are handed off immediately
            for i in range(n - 2, -1, -1):
                # Working backward from the end:
                # If wizard i+1 starts at time X, then wizard i must finish exactly at time X
                # Since wizard i+1 takes skill[i+1] * potion time, and finishes at f[i+1],
                # wizard i+1 must have started at f[i+1] - skill[i+1] * potion
                # This becomes the new free time for wizard i
                f[i] = f[i + 1] - skill[i + 1] * potion
        
        # The result is when the last wizard finishes with the last potion
        return f[n - 1]