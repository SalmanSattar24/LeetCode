# # 2692 - Take Gifts From the Richest Pile
#
# Difficulty: Easy
#
# You are given an integer array gifts denoting the number of gifts in various
# piles. Every second, you do the following:
#
#
# Choose the pile with the maximum number of gifts. If there is more than one pile
# with the maximum number of gifts, choose any. Reduce the number of gifts in the
# pile to the floor of the square root of the original number of gifts in the
# pile.
#
#
# Return the number of gifts remaining after k seconds.
#
#
# Example 1:
#
#
# Input: gifts = [25,64,9,4,100], k = 4 Output: 29 Explanation: The gifts are
# taken in the following way:
# - In the first second, the last pile is chosen and 10 gifts are left behind.
# - Then the second pile is chosen and 8 gifts are left behind.
# - After that the first pile is chosen and 5 gifts are left behind.
# - Finally, the last pile is chosen again and 3 gifts are left behind.
# The final remaining gifts are [5,8,9,4,3], so the total number of gifts
# remaining is 29.
#
#
# Example 2:
#
#
# Input: gifts = [1,1,1,1], k = 4 Output: 4 Explanation: In this case, regardless
# which pile you choose, you have to leave behind 1 gift in each pile. That is,
# you can't take any pile with you. So, the total gifts remaining are 4.
#
#
#
# Constraints:
#
#
# 1 <= gifts.length <= 103 1 <= gifts[i] <= 109 1 <= k <= 103
#

class Solution:
    def pickGifts(self, gifts: List[int], k: int) -> int:
        """
        Algorithm to simulate gift picking process where in each step we:
        1. Take the pile with maximum gifts
        2. Take square root of that number
        3. Leave the floor of that square root in the pile
        4. Repeat k times
        
        Args:
            gifts (List[int]): Array of gift piles where gifts[i] is number of gifts in ith pile
            k (int): Number of operations to perform
            
        Returns:
            int: Total number of gifts remaining after k operations
        """
        
        # Initialize max heap - Python only has min heap, so we negate values to simulate max heap
        max_heap = []

        # Convert input array into max heap by negating values
        for item in gifts:
            heappush(max_heap, -item)  # Negate to convert min heap to max heap
        
        # Perform k operations
        for i in range(k):
            # Get maximum gift pile (need to negate again to get actual value)
            gift = heappop(max_heap)
            
            # Calculate remaining gifts after taking square root and floor
            remaining = floor(sqrt(-gift))
            
            # Push remaining gifts back to heap (negated again for max heap property)
            heappush(max_heap, -remaining)
        
        # Return sum of all remaining gifts
        # Need to negate sum since all values in heap are negative
        return -sum(max_heap)

"""
Example usage:
gifts = [25,64,9,4,100]
k = 4
solution = Solution()
print(solution.pickGifts(gifts, k))  # Output: 29
"""