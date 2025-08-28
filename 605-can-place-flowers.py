# # 605 - Can Place Flowers
#
# Difficulty: Easy
#
# You have a long flowerbed in which some of the plots are planted, and some are
# not. However, flowers cannot be planted in adjacent plots.
#
# Given an integer array flowerbed containing 0's and 1's, where 0 means empty and
# 1 means not empty, and an integer n, return true if n new flowers can be planted
# in the flowerbed without violating the no-adjacent-flowers rule and false
# otherwise.
#
#
# Example 1: Input: flowerbed = [1,0,0,0,1], n = 1 Output: true Example 2: Input:
# flowerbed = [1,0,0,0,1], n = 2 Output: false
#
#
# Constraints:
#
#
# 1 <= flowerbed.length <= 2 * 104 flowerbed[i] is 0 or 1. There are no two
# adjacent flowers in flowerbed. 0 <= n <= flowerbed.length
#

from typing import List

class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        """
        Determine if n new flowers can be planted in the flowerbed without violating the no-adjacent-flowers rule.
        """
        
        i = 0
        while i < len(flowerbed) and n > 0:
            # Check if the current position is empty
            if flowerbed[i] == 0:
                # Check if the previous and next positions are empty or out of bounds
                prev_empty = (i == 0) or (flowerbed[i - 1] == 0)
                next_empty = (i == len(flowerbed) - 1) or (flowerbed[i + 1] == 0)
                
                if prev_empty and next_empty:
                    # Plant a flower at the current position
                    flowerbed[i] = 1
                    n -= 1
                    # Skip the next position since we just planted a flower
                    i += 1
            
            # Move to the next position
            i += 1
        
        # If we have planted all required flowers, return True
        return n == 0
