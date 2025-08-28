# # 432 - All O`one Data Structure
#
# Difficulty: Hard
#
# Design a data structure to store the strings' count with the ability to return
# the strings with minimum and maximum counts.
#
# Implement the AllOne class:
#
#
# AllOne() Initializes the object of the data structure. inc(String key)
# Increments the count of the string key by 1. If key does not exist in the data
# structure, insert it with count 1. dec(String key) Decrements the count of the
# string key by 1. If the count of key is 0 after the decrement, remove it from
# the data structure. It is guaranteed that key exists in the data structure
# before the decrement. getMaxKey() Returns one of the keys with the maximal
# count. If no element exists, return an empty string "". getMinKey() Returns one
# of the keys with the minimum count. If no element exists, return an empty string
# "".
#
#
# Note that each function must run in O(1) average time complexity.
#
#
# Example 1:
#
#
# Input ["AllOne", "inc", "inc", "getMaxKey", "getMinKey", "inc", "getMaxKey",
# "getMinKey"] [[], ["hello"], ["hello"], [], [], ["leet"], [], []] Output [null,
# null, null, "hello", "hello", null, "hello", "leet"]
#
# Explanation AllOne allOne = new AllOne(); allOne.inc("hello");
# allOne.inc("hello"); allOne.getMaxKey(); // return "hello" allOne.getMinKey();
# // return "hello" allOne.inc("leet"); allOne.getMaxKey(); // return "hello"
# allOne.getMinKey(); // return "leet"
#
#
#
# Constraints:
#
#
# 1 <= key.length <= 10 key consists of lowercase English letters. It is
# guaranteed that for each call to dec, key is existing in the data structure. At
# most 5 * 104 calls will be made to inc, dec, getMaxKey, and getMinKey.
#

class Node:
    def __init__(self, freq):
        """Initialize node in doubly-linked list
        Args:
            freq: Frequency count for this node
        """
        self.freq = freq        # Store frequency count
        self.keys = set()       # Set of strings with this frequency
        self.prev = None        # Previous node in doubly-linked list
        self.next = None        # Next node in doubly-linked list

class AllOne:
    def __init__(self):
        """Initialize All-One data structure
        - Uses doubly-linked list to maintain frequency order
        - Uses hash map for O(1) key lookup
        """
        self.str_map = {}           # Maps string -> node containing it
        self.head = Node(0)         # Dummy head node (freq = 0)
        self.tail = Node(0)         # Dummy tail node (freq = 0)
        self.head.next = self.tail  # Link head -> tail
        self.tail.prev = self.head  # Link tail -> head

    def inc(self, key: str) -> None:
        """Increment frequency of key by 1 or add key with freq 1
        Args:
            key: String key to increment
        """
        if key in self.str_map:
            # Key exists - increment its frequency
            node = self.str_map[key]        # Current node containing key
            freq = node.freq                 # Current frequency
            node.keys.remove(key)            # Remove key from current freq set
            
            next_node = node.next           # Get next node
            
            if next_node == self.tail or next_node.freq != freq + 1:
                # Need new node for freq+1
                new_node = Node(freq + 1)    # Create new freq+1 node
                new_node.keys.add(key)       # Add key to new node
                
                # Insert new_node between node and next_node
                node.next = new_node         # Link current -> new
                new_node.prev = node         # Link new -> current
                new_node.next = next_node    # Link new -> next
                next_node.prev = new_node    # Link next -> new
                
                self.str_map[key] = new_node # Update map to point to new node
            else:
                # Next node has freq+1, add key there
                next_node.keys.add(key)      # Add key to next node
                self.str_map[key] = next_node # Update map
            
            if not node.keys:
                # Remove empty nodes to maintain clean list
                self.removeNode(node)
        else:
            # New key - add with frequency 1
            first_node = self.head.next      # Get first real node

            if first_node == self.tail or first_node.freq > 1:
                # Need new freq-1 node
                new_node = Node(1)           # Create new node
                new_node.keys.add(key)       # Add key to new node
                
                # Insert after head
                self.head.next = new_node    # Link head -> new
                new_node.prev = self.head    # Link new -> head
                new_node.next = first_node   # Link new -> first
                first_node.prev = new_node   # Link first -> new
                
                self.str_map[key] = new_node # Add to map
            else:
                # Add to existing freq-1 node
                first_node.keys.add(key)     # Add key to first node
                self.str_map[key] = first_node # Add to map
            
    def dec(self, key: str) -> None:
        """Decrement frequency of key by 1, remove if freq becomes 0
        Args:
            key: String key to decrement
        """
        if key not in self.str_map:
            return                  # Key doesn't exist
        
        node = self.str_map[key]   # Current node containing key
        node.keys.remove(key)      # Remove key from current freq set
        freq = node.freq           # Current frequency

        if freq == 1:
            # Key will have freq 0, remove it
            del self.str_map[key]
        else:
            # Need to move key to freq-1 node
            prev_node = node.prev

            if prev_node == self.head or prev_node.freq != freq - 1:
                # Need new freq-1 node
                new_node = Node(freq - 1)    # Create new node
                new_node.keys.add(key)       # Add key to new node
                
                # Insert new_node between prev_node and node
                prev_node.next = new_node    # Link prev -> new
                new_node.prev = prev_node    # Link new -> prev
                new_node.next = node         # Link new -> current
                node.prev = new_node         # Link current -> new
                
                self.str_map[key] = new_node # Update map
            else:
                # Add to existing freq-1 node
                prev_node.keys.add(key)      # Add key to prev node
                self.str_map[key] = prev_node # Update map
        
        if not node.keys:
            # Remove empty nodes
            self.removeNode(node)

    def getMaxKey(self) -> str:
        """Get string key with maximum frequency
        Returns:
            str: Any key with max frequency, or empty string if no keys exist
        """
        if self.tail.prev == self.head:
            return ""  # List is empty
        return next(iter(self.tail.prev.keys))  # Get any key from highest freq node

    def getMinKey(self) -> str:
        """Get string key with minimum frequency
        Returns:
            str: Any key with min frequency, or empty string if no keys exist
        """
        if self.head.next == self.tail:
            return ""  # List is empty
        return next(iter(self.head.next.keys))  # Get any key from lowest freq node

    def removeNode(self, node):
        """Remove node from doubly-linked list
        Args:
            node: Node to remove
        """
        prev_node = node.prev       # Get previous node
        next_node = node.next       # Get next node
        # Update links to bypass node
        prev_node.next = next_node  # Link prev -> next
        next_node.prev = prev_node  # Link next -> prev