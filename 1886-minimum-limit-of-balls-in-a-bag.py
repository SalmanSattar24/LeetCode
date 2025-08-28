# # 1886 - Minimum Limit of Balls in a Bag
#
# Difficulty: Medium
#
# You are given an integer array nums where the ith bag contains nums[i] balls.
# You are also given an integer maxOperations.
#
# You can perform the following operation at most maxOperations times:
#
#
# Take any bag of balls and divide it into two new bags with a positive number of
# balls.
#
#
# For example, a bag of 5 balls can become two new bags of 1 and 4 balls, or two
# new bags of 2 and 3 balls.
#
#
#
#
# Your penalty is the maximum number of balls in a bag. You want to minimize your
# penalty after the operations.
#
# Return the minimum possible penalty after performing the operations.
#
#
# Example 1:
#
#
# Input: nums = [9], maxOperations = 2 Output: 3 Explanation:
# - Divide the bag with 9 balls into two bags of sizes 6 and 3. [9] -> [6,3].
# - Divide the bag with 6 balls into two bags of sizes 3 and 3. [6,3] -> [3,3,3].
# The bag with the most number of balls has 3 balls, so your penalty is 3 and you
# should return 3.
#
#
# Example 2:
#
#
# Input: nums = [2,4,8,2], maxOperations = 4 Output: 2 Explanation:
# - Divide the bag with 8 balls into two bags of sizes 4 and 4. [2,4,8,2] ->
#   [2,4,4,4,2].
# - Divide the bag with 4 balls into two bags of sizes 2 and 2. [2,4,4,4,2] ->
#   [2,2,2,4,4,2].
# - Divide the bag with 4 balls into two bags of sizes 2 and 2. [2,2,2,4,4,2] ->
#   [2,2,2,2,2,4,2].
# - Divide the bag with 4 balls into two bags of sizes 2 and 2. [2,2,2,2,2,4,2] ->
#   [2,2,2,2,2,2,2,2].
# The bag with the most number of balls has 2 balls, so your penalty is 2, and you
# should return 2.
#
#
#
# Constraints:
#
#
# 1 <= nums.length <= 105 1 <= maxOperations, nums[i] <= 109
#

class Solution:
    def minimumSize(self, nums: List[int], maxOperations: int) -> int:
        """
        Binary search solution for minimum possible maximum bag size after operations.
        
        Args:
            nums: List of integers representing number of balls in each bag
            maxOperations: Maximum number of allowed splitting operations
            
        Returns:
            Integer representing minimum possible maximum bag size
        """
        
        def can_minimize_penalty(max_balls):
            """
            Helper function to check if we can achieve target max_balls size
            using allowed number of operations.
            
            For each bag:
            - Calculate splits needed = ceil(current_balls/target_size) - 1
            - Add up total operations needed
            - Check if total operations exceeds maxOperations
            
            Args:
                max_balls: Target maximum bag size we're checking
                
            Returns:
                Boolean indicating if max_balls size is achievable
            """
            ops = 0  # Track total operations needed

            for num in nums:
                # For each bag, calculate splits needed to get max_balls size
                # ceil(num/max_balls) gives number of resulting bags
                # Subtract 1 to get number of split operations needed
                ops += ceil(num / max_balls) - 1

                # Early exit if we exceed maxOperations
                if ops > maxOperations:
                    return False
                    
            return True
        
        # Binary search implementation:
        # Search space is from 1 to max bag size
        # For each mid point, check if that max size is achievable
        # If achievable, try smaller sizes (right = mid)
        # If not achievable, must use larger sizes (left = mid + 1)
        
        left, right = 1, max(nums)  # Search space boundaries
        res = right  # Track minimum achievable size found

        while left < right:
            mid = (left + right) // 2  # Calculate midpoint
            
            if can_minimize_penalty(mid):
                # Mid size is achievable, record it and try smaller
                res = mid  
                right = mid
            else:
                # Mid size not achievable, must try larger
                left = mid + 1
        
        return res

"""
Time Complexity: O(n * log M) where:
- n is length of nums array 
- M is maximum value in nums
- log M from binary search iterations
- n from checking each number in can_minimize_penalty()

Space Complexity: O(1) - only uses constant extra space
"""