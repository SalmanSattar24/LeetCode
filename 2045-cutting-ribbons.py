# # 2045 - Cutting Ribbons
#
# Difficulty: Medium
#
# You are given an integer array ribbons, where ribbons[i] represents the length
# of the ith ribbon, and an integer k. You may cut any of the ribbons into any
# number of segments of positive integer lengths, or perform no cuts at all.
#
#
# For example, if you have a ribbon of length 4, you can:
#
#
# Keep the ribbon of length 4, Cut it into one ribbon of length 3 and one ribbon
# of length 1, Cut it into two ribbons of length 2, Cut it into one ribbon of
# length 2 and two ribbons of length 1, or Cut it into four ribbons of length 1.
#
#
#
#
# Your task is to determine the maximum length of ribbon, x, that allows you to
# cut at least k ribbons, each of length x. You can discard any leftover ribbon
# from the cuts. If it is impossible to cut k ribbons of the same length, return
# 0.
#
#
# Example 1:
#
#
# Input: ribbons = [9,7,5], k = 3 Output: 5 Explanation:
# - Cut the first ribbon to two ribbons, one of length 5 and one of length 4.
# - Cut the second ribbon to two ribbons, one of length 5 and one of length 2.
# - Keep the third ribbon as it is.
# Now you have 3 ribbons of length 5.
#
# Example 2:
#
#
# Input: ribbons = [7,5,9], k = 4 Output: 4 Explanation:
# - Cut the first ribbon to two ribbons, one of length 4 and one of length 3.
# - Cut the second ribbon to two ribbons, one of length 4 and one of length 1.
# - Cut the third ribbon to three ribbons, two of length 4 and one of length 1.
# Now you have 4 ribbons of length 4.
#
#
# Example 3:
#
#
# Input: ribbons = [5,7,9], k = 22 Output: 0 Explanation: You cannot obtain k
# ribbons of the same positive integer length.
#
#
#
# Constraints:
#
#
# 1 <= ribbons.length <= 105 1 <= ribbons[i] <= 105 1 <= k <= 109
#

class Solution:
    """
    LeetCode: Cutting Ribbons
    Find maximum length to cut ribbons into k equal pieces.
    Uses binary search to find optimal length.
    """
    
    def maxLength(self, ribbons: List[int], k: int) -> int:
        """
        Find maximum possible length to cut ribbons into k equal pieces.
        
        Args:
            ribbons: List of ribbon lengths
            k: Number of equal-length pieces needed
            
        Returns:
            Maximum possible length of each piece
            
        Time Complexity: O(n * log(max(ribbons)))
        Space Complexity: O(1)
        """
        
        def is_possible(x: int) -> bool:
            """
            Helper function to check if we can cut ribbons into k pieces of length x.
            
            Args:
                x: Length to check
                
            Returns:
                True if we can get >= k pieces of length x
                False otherwise
                
            Example:
                ribbons = [9,7,5], x = 3, k = 8
                9//3 = 3 pieces
                7//3 = 2 pieces 
                5//3 = 1 piece
                Total = 6 pieces < k(8), so return False
            """
            total_ribbons = 0  # Track total pieces we can get

            for r in ribbons:
                # Integer division gives number of pieces from this ribbon
                total_ribbons += r // x
            
            return total_ribbons >= k
        
        # Binary search boundaries
        left, right = 1, max(ribbons)  # Possible lengths are 1 to max ribbon length
        res = 0  # Store best valid length found
        
        # Binary search for maximum valid length
        while left <= right:
            # Try middle length
            mid = (left + right) // 2
            
            if is_possible(mid):
                # Current length works, try larger lengths
                res = mid  # Update best found
                left = mid + 1
            else:
                # Current length too large, try smaller
                right = mid - 1
        
        return res