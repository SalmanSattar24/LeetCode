# # 232 - Implement Queue using Stacks
#
# Difficulty: Easy
#
# Implement a first in first out (FIFO) queue using only two stacks. The
# implemented queue should support all the functions of a normal queue (push,
# peek, pop, and empty).
#
# Implement the MyQueue class:
#
#
# void push(int x) Pushes element x to the back of the queue. int pop() Removes
# the element from the front of the queue and returns it. int peek() Returns the
# element at the front of the queue. boolean empty() Returns true if the queue is
# empty, false otherwise.
#
#
# Notes:
#
#
# You must use only standard operations of a stack, which means only push to top,
# peek/pop from top, size, and is empty operations are valid. Depending on your
# language, the stack may not be supported natively. You may simulate a stack
# using a list or deque (double-ended queue) as long as you use only a stack's
# standard operations.
#
#
#
# Example 1:
#
#
# Input ["MyQueue", "push", "push", "peek", "pop", "empty"] [[], [1], [2], [], [],
# []] Output [null, null, null, 1, 1, false]
#
# Explanation MyQueue myQueue = new MyQueue(); myQueue.push(1); // queue is: [1]
# myQueue.push(2); // queue is: [1, 2] (leftmost is front of the queue)
# myQueue.peek(); // return 1 myQueue.pop(); // return 1, queue is [2]
# myQueue.empty(); // return false
#
#
#
# Constraints:
#
#
# 1 <= x <= 9 At most 100 calls will be made to push, pop, peek, and empty. All
# the calls to pop and peek are valid.
#
#
#
# Follow-up: Can you implement the queue such that each operation is amortized
# O(1) time complexity? In other words, performing n operations will take overall
# O(n) time even if one of those operations may take longer.

from collections import deque

class MyQueue:
    def __init__(self):
        # Initialize two lists to act as our stacks.
        # push_stack will primarily be used for adding new elements.
        # pop_stack will primarily be used for removing and peeking elements,
        # ensuring FIFO order.
        self.push_stack = []
        self.pop_stack = []

    def push(self, x: int) -> None:
        # Add the new element 'x' to the top of the push_stack.
        # This is a standard stack push operation.
        self.push_stack.append(x)

    def pop(self) -> int:
        # Before popping, ensure that pop_stack has elements.
        # If pop_stack is empty, it means we need to transfer elements
        # from push_stack to pop_stack to reverse their order and maintain FIFO.
        if not self.pop_stack:
            self.moveToPopStack()
        
        # If pop_stack is still empty after potential transfer (meaning the queue is truly empty),
        # this case is generally handled by problem constraints that guarantee valid calls.
        # Otherwise, we would raise an error or return a special value.
        
        # Pop and return the element from the top of the pop_stack.
        # This element will be the front of our conceptual queue due to the transfer logic.
        return self.pop_stack.pop()

    def peek(self) -> int:
        # Similar to pop, ensure pop_stack is populated for peeking.
        if not self.pop_stack:
            self.moveToPopStack()
        
        # Return the top element of the pop_stack without removing it.
        # This element is the front of our conceptual queue.
        # In Python lists, -1 accesses the last element (the top of the stack).
        return self.pop_stack[-1]

    def empty(self) -> bool:
        # The queue is empty if both the push_stack and pop_stack are empty.
        # If elements exist in either, the queue is not empty.
        if not self.pop_stack and not self.push_stack:
            return True
        return False

    def moveToPopStack(self) -> None:
        # This helper method transfers all elements from push_stack to pop_stack.
        # This is crucial for maintaining the FIFO order when performing pop or peek.
        # Elements popped from push_stack (LIFO) are appended to pop_stack,
        # effectively reversing their order and making the oldest element
        # (first pushed into push_stack) appear at the top of pop_stack.
        while self.push_stack:
            self.pop_stack.append(self.push_stack.pop())


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top() # Note: The example uses .top() but the class has .peek().
#                    # Assuming .top() here refers to .peek().
# param_4 = obj.empty()