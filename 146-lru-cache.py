# # 146 - LRU Cache
#
# Difficulty: Medium
#
# Design a data structure that follows the constraints of a Least Recently Used
# (LRU) cache.
#
# Implement the LRUCache class:
#
#
# LRUCache(int capacity) Initialize the LRU cache with positive size capacity. int
# get(int key) Return the value of the key if the key exists, otherwise return -1.
# void put(int key, int value) Update the value of the key if the key exists.
# Otherwise, add the key-value pair to the cache. If the number of keys exceeds
# the capacity from this operation, evict the least recently used key.
#
#
# The functions get and put must each run in O(1) average time complexity.
#
#
# Example 1:
#
#
# Input ["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get",
# "get"] [[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]] Output
# [null, null, null, 1, null, -1, null, -1, 3, 4]
#
# Explanation LRUCache lRUCache = new LRUCache(2); lRUCache.put(1, 1); // cache is
# {1=1} lRUCache.put(2, 2); // cache is {1=1, 2=2} lRUCache.get(1);    // return 1
# lRUCache.put(3, 3); // LRU key was 2, evicts key 2, cache is {1=1, 3=3}
# lRUCache.get(2);    // returns -1 (not found) lRUCache.put(4, 4); // LRU key was
# 1, evicts key 1, cache is {4=4, 3=3} lRUCache.get(1);    // return -1 (not
# found) lRUCache.get(3);    // return 3 lRUCache.get(4);    // return 4
#
#
#
# Constraints:
#
#
# 1 <= capacity <= 3000 0 <= key <= 104 0 <= value <= 105 At most 2 * 105 calls
# will be made to get and put.
#

class Node:
    def __init__(self, key: int, value: int):
        self.key = key
        self.value = value
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity  # Maximum capacity of the LRU cache
        self.cache = {}  # Dictionary to store key-node pairs for O(1) access
        self.head = Node(0, 0)  # Dummy head node of the doubly linked list
        self.tail = Node(0, 0)  # Dummy tail node of the doubly linked list
        self.head.next = self.tail  # Initialize the head's next to the tail
        self.tail.prev = self.head  # Initialize the tail's prev to the head

    def remove_node(self, node: Node):
        """Remove a node from the doubly linked list."""
        prev = node.prev  # Get the previous node
        next = node.next  # Get the next node
        prev.next = next  # Link the previous node to the next node
        next.prev = prev  # Link the next node to the previous node

    def add_node(self, node: Node):
        """Add a node right after the head."""
        next = self.head.next  # Get the node currently after the head
        self.head.next = node  # Link the head to the new node
        node.next = next  # Link the new node to the next node
        next.prev = node  # Link the next node back to the new node
        node.prev = self.head  # Link the new node back to the head

    def get(self, key: int) -> int:
        """Return the value of the key if the key exists, otherwise return -1."""
        if key in self.cache:
            node = self.cache[key]  # Get the node from the cache
            self.remove_node(node)  # Remove the node from its current position
            self.add_node(node)  # Add the node right after the head (most recently used)
            return node.value  # Return the value of the node
        return -1  # Return -1 if the key does not exist

    def put(self, key: int, value: int) -> None:
        """Update the value of the key if the key exists. Otherwise, add the key-value pair to the cache."""
        if key in self.cache:
            self.remove_node(self.cache[key])  # Remove the old node if it exists
        
        node = Node(key, value)  # Create a new node
        self.add_node(node)  # Add the new node right after the head
        self.cache[key] = node  # Add the new node to the cache

        if len(self.cache) > self.capacity:
            lru = self.tail.prev  # Get the least recently used node (node before the tail)
            self.remove_node(lru)  # Remove the least recently used node
            del self.cache[lru.key]  # Remove the least recently used node from the cache


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)
