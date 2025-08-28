# # 15 - 3Sum
#
# Difficulty: Medium
#
# Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k]]
# such that i != j, i != k, and j != k, and nums[i] + nums[j] + nums[k] == 0.
#
# Notice that the solution set must not contain duplicate triplets.
#
#
# Example 1:
#
#
# Input: nums = [-1,0,1,2,-1,-4] Output: [[-1,-1,2],[-1,0,1]] Explanation: nums[0]
# + nums[1] + nums[2] = (-1) + 0 + 1 = 0. nums[1] + nums[2] + nums[4] = 0 + 1 +
# (-1) = 0. nums[0] + nums[3] + nums[4] = (-1) + 2 + (-1) = 0. The distinct
# triplets are [-1,0,1] and [-1,-1,2]. Notice that the order of the output and the
# order of the triplets does not matter.
#
#
# Example 2:
#
#
# Input: nums = [0,1,1] Output: [] Explanation: The only possible triplet does not
# sum up to 0.
#
#
# Example 3:
#
#
# Input: nums = [0,0,0] Output: [[0,0,0]] Explanation: The only possible triplet
# sums up to 0.
#
#
#
# Constraints:
#
#
# 3 <= nums.length <= 3000 -105 <= nums[i] <= 105
#

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        """
        Find all unique triplets in the array that sum to zero.
        Args:
            nums: List of integers
        Returns:
            List of unique triplets [a, b, c] such that a + b + c = 0
        """
        # Initialize the result list to store all valid triplets
        res = []
        
        # Sort the array to make it easier to avoid duplicates and use two-pointer technique
        nums.sort()
        
        # Iterate through the array to fix the first element of the triplet
        for i, a in enumerate(nums):
            # Skip duplicate values for the first element to avoid duplicate triplets
            if i > 0 and a == nums[i - 1]:
                continue
            
            # Initialize two pointers:
            # 'l' starts just after the current element 'a'
            # 'r' starts at the end of the array
            l = i + 1
            r = len(nums) - 1

            # Use two-pointer technique to find pairs that sum to -a
            while l < r:
                # Calculate the sum of the current triplet
                three_sum = a + nums[l] + nums[r]

                # If the sum is greater than 0, move the right pointer left
                # This decreases the sum since the array is sorted
                if three_sum > 0:
                    r -= 1
                
                # If the sum is less than 0, move the left pointer right
                # This increases the sum since the array is sorted
                elif three_sum < 0:
                    l += 1
                
                # If the sum is exactly 0, we found a valid triplet
                else:
                    # Add the triplet to the result list
                    res.append([a, nums[l], nums[r]])
                    
                    # Move the left pointer to the right to find the next unique pair
                    l += 1

                    # Skip duplicate values for the second element of the triplet
                    # Ensure that nums[l] is not the same as nums[l - 1]
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1
        
        # Return the list of unique triplets
        return res

# Algorithm explanation:
# 1. Sort the array to simplify duplicate handling and enable two-pointer technique.
# 2. Fix the first element of the triplet using a loop.
# 3. Use two pointers to find pairs that sum to the negative of the fixed element.
# 4. Skip duplicate values for both the first and second elements to avoid duplicate triplets.
# 5. Add valid triplets to the result list.

# Example:
# Input: nums = [-1, 0, 1, 2, -1, -4]
# Sorted: nums = [-4, -1, -1, 0, 1, 2]
# Iteration:
# i=0, a=-4: No valid triplets
# i=1, a=-1: Found [-1, -1, 2] and [-1, 0, 1]
# i=2, a=-1: Skip (duplicate)
# i=3, a=0: No valid triplets
# Output: [[-1, -1, 2], [-1, 0, 1]]

# Edge cases:
# 1. Empty array -> []
# 2. Array with fewer than 3 elements -> []
# 3. No valid triplets -> []
# 4. Array with all zeros -> [[0, 0, 0]]

# Time complexity:
# - Sorting: O(n log n)
# - Two-pointer search for each element: O(n)
# - Total: O(n^2)

# Space complexity:
# - O(1) additional space (in-place sorting and result list)