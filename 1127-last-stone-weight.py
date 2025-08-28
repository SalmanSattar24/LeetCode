# # 1127 - Last Stone Weight
#
# Difficulty: Easy
#
# You are given an array of integers stones where stones[i] is the weight of the
# ith stone.
#
# We are playing a game with the stones. On each turn, we choose the heaviest two
# stones and smash them together. Suppose the heaviest two stones have weights x
# and y with x <= y. The result of this smash is:
#
#
# If x == y, both stones are destroyed, and If x != y, the stone of weight x is
# destroyed, and the stone of weight y has new weight y - x.
#
#
# At the end of the game, there is at most one stone left.
#
# Return the weight of the last remaining stone. If there are no stones left,
# return 0.
#
#
# Example 1:
#
#
# Input: stones = [2,7,4,1,8,1] Output: 1 Explanation: We combine 7 and 8 to get 1
# so the array converts to [2,4,1,1,1] then, we combine 2 and 4 to get 2 so the
# array converts to [2,1,1,1] then, we combine 2 and 1 to get 1 so the array
# converts to [1,1,1] then, we combine 1 and 1 to get 0 so the array converts to
# [1] then that's the value of the last stone.
#
#
# Example 2:
#
#
# Input: stones = [1] Output: 1
#
#
#
# Constraints:
#
#
# 1 <= stones.length <= 30 1 <= stones[i] <= 1000
#

from typing import List
from heapq import heappush, heappop

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        """
        Calculates the weight of the last remaining stone after repeatedly smashing pairs of stones.

        Args:
            stones: A list of integers representing the weights of the stones.

        Returns:
            The weight of the last remaining stone. If all stones are destroyed, returns 0.
        """

        # Initialize an empty list to use as a max-heap (by negating the stone weights)
        stones_heap = []

        # Push all the stone weights onto the heap, negating them to simulate a max-heap
        for stone in stones:
            heappush(stones_heap, -stone)

        # Continue while there is more than one stone in the heap
        while len(stones_heap) > 1:
            # Extract the two heaviest stones (remember they're negative in the heap)
            s1 = -heappop(stones_heap)
            s2 = -heappop(stones_heap)

            # Calculate the weight of the remaining stone after the smash operation
            rem_stone = abs(s1 - s2)

            # If there is a remaining stone, push it back onto the heap (negated)
            if rem_stone > 0:
                heappush(stones_heap, -rem_stone)

        # If there's a single stone left, return its weight (negated back to positive)
        if stones_heap:
            return -stones_heap[-1]
        
        # If the heap is empty, it means all stones are destroyed, return 0
        return 0
