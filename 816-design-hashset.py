# # 816 - Design HashSet
#
# Difficulty: Easy
#
# Design a HashSet without using any built-in hash table libraries.
#
# Implement MyHashSet class:
#
#
# void add(key) Inserts the value key into the HashSet. bool contains(key) Returns
# whether the value key exists in the HashSet or not. void remove(key) Removes the
# value key in the HashSet. If key does not exist in the HashSet, do nothing.
#
#
#
# Example 1:
#
#
# Input ["MyHashSet", "add", "add", "contains", "contains", "add", "contains",
# "remove", "contains"] [[], [1], [2], [1], [3], [2], [2], [2], [2]] Output [null,
# null, null, true, false, null, true, null, false]
#
# Explanation MyHashSet myHashSet = new MyHashSet(); myHashSet.add(1);      // set
# = [1] myHashSet.add(2);      // set = [1, 2] myHashSet.contains(1); // return
# True myHashSet.contains(3); // return False, (not found) myHashSet.add(2);
# // set = [1, 2] myHashSet.contains(2); // return True myHashSet.remove(2);   //
# set = [1] myHashSet.contains(2); // return False, (already removed)
#
#
# Constraints:
#
#
# 0 <= key <= 106 At most 104 calls will be made to add, remove, and contains.
#

class MyHashSet:
    def __init__(self):
        # We use a boolean array to represent the hash set.
        # The key range is [0, 1000000], so we need an array of size 1000001.
        # Each index in the array corresponds to a possible key, with True indicating presence.
        self.array = [False] * 1000001

    def add(self, key: int) -> None:
        # Adds a key to the hash set.
        # We simply set the corresponding index in the array to True.
        self.array[key] = True

    def remove(self, key: int) -> None:
        # Removes a key from the hash set.
        # We set the corresponding index in the array to False.
        self.array[key] = False

    def contains(self, key: int) -> bool:
        # Checks if a key exists in the hash set.
        # If the value at the index is not False, return True; otherwise, return False.
        # This can be simplified to just `return self.array[key]` since it's already a boolean.
        if self.array[key] != False:
            return True
        else:
            return False


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)