# # 281 - Zigzag Iterator
#
# Difficulty: Medium
#
# Given two vectors of integers v1 and v2, implement an iterator to return their
# elements alternately.
#
# Implement the ZigzagIterator class:
#
#
# ZigzagIterator(List<int> v1, List<int> v2) initializes the object with the two
# vectors v1 and v2. boolean hasNext() returns true if the iterator still has
# elements, and false otherwise. int next() returns the current element of the
# iterator and moves the iterator to the next element.
#
#
#
# Example 1:
#
#
# Input: v1 = [1,2], v2 = [3,4,5,6] Output: [1,3,2,4,5,6] Explanation: By calling
# next repeatedly until hasNext returns false, the order of elements returned by
# next should be: [1,3,2,4,5,6].
#
#
# Example 2:
#
#
# Input: v1 = [1], v2 = [] Output: [1]
#
#
# Example 3:
#
#
# Input: v1 = [], v2 = [1] Output: [1]
#
#
#
# Constraints:
#
#
# 0 <= v1.length, v2.length <= 1000 1 <= v1.length + v2.length <= 2000 -231 <=
# v1[i], v2[i] <= 231 - 1
#
#
#
# Follow up: What if you are given k vectors? How well can your code be extended
# to such cases?
#
# Clarification for the follow-up question:
#
# The "Zigzag" order is not clearly defined and is ambiguous for k > 2 cases. If
# "Zigzag" does not look right to you, replace "Zigzag" with "Cyclic".
#
# Follow-up Example:
#
#
# Input: v1 = [1,2,3], v2 = [4,5,6,7], v3 = [8,9] Output: [1,4,8,2,5,9,3,6,7]
#

from collections import deque
from typing import List

class ZigzagIterator:
    """
    An iterator that iterates through two lists in a zigzag fashion.
    For example, given v1 = [1, 2] and v2 = [3, 4, 5, 6],
    it will return 1, 3, 2, 4, 5, 6 sequentially.
    """
    def __init__(self, v1: List[int], v2: List[int]):
        """
        Initializes the ZigzagIterator with two input lists.

        Args:
            v1 (List[int]): The first list of integers.
            v2 (List[int]): The second list of integers.

        The iterator maintains a deque (double-ended queue) called 'self.main_deque'.
        Each element in this deque is itself a deque representing one of the input lists.
        We use deque for efficient popleft() operations, which are needed to get the next list.
        We only add a list to the main deque if it's not empty.
        """
        self.main_deque = deque()

        # Convert the input lists to deques for efficient removal from the front.
        # If v1 is not empty, add its deque representation to the main deque.
        if v1:
            self.main_deque.append(deque(v1))
        # If v2 is not empty, add its deque representation to the main deque.
        if v2:
            self.main_deque.append(deque(v2))

    def next(self) -> int:
        """
        Returns the next element in the zigzag iteration.

        Returns:
            int: The next element from either v1 or v2 in a zigzag order.

        Raises:
            StopIteration: If there are no more elements to iterate through.
        """
        # If the main deque is empty, it means we have iterated through all elements.
        if not self.main_deque:
            raise StopIteration("No more elements")

        # Get the deque at the front of the main deque. This represents the list
        # from which we will take the next element.
        queue = self.main_deque.popleft()

        # Get the first element from the current queue (which is a deque representing v1 or v2).
        val = queue.popleft()

        # If the current queue still has elements after popping one, put it back
        # at the end of the main deque. This ensures that we'll visit the remaining
        # elements of this list in subsequent calls to next(), alternating with
        # elements from other lists in the main deque.
        if queue:
            self.main_deque.append(queue)

        # Return the extracted value.
        return val

    def hasNext(self) -> bool:
        """
        Checks if there are more elements to iterate through.

        Returns:
            bool: True if there are more elements, False otherwise.
        """
        # The iterator has more elements if the main deque is not empty.
        if self.main_deque:
            return True
        else:
            return False

# Your ZigzagIterator object will be instantiated and called as such:
# i, v = ZigzagIterator(v1, v2), []
# while i.hasNext(): v.append(i.next())