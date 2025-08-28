# # 817 - Design HashMap
#
# Difficulty: Easy
#
# Design a HashMap without using any built-in hash table libraries.
#
# Implement the MyHashMap class:
#
#
# MyHashMap() initializes the object with an empty map. void put(int key, int
# value) inserts a (key, value) pair into the HashMap. If the key already exists
# in the map, update the corresponding value. int get(int key) returns the value
# to which the specified key is mapped, or -1 if this map contains no mapping for
# the key. void remove(key) removes the key and its corresponding value if the map
# contains the mapping for the key.
#
#
#
# Example 1:
#
#
# Input ["MyHashMap", "put", "put", "get", "get", "put", "get", "remove", "get"]
# [[], [1, 1], [2, 2], [1], [3], [2, 1], [2], [2], [2]] Output [null, null, null,
# 1, -1, null, 1, null, -1]
#
# Explanation MyHashMap myHashMap = new MyHashMap(); myHashMap.put(1, 1); // The
# map is now [[1,1]] myHashMap.put(2, 2); // The map is now [[1,1], [2,2]]
# myHashMap.get(1);    // return 1, The map is now [[1,1], [2,2]]
# myHashMap.get(3);    // return -1 (i.e., not found), The map is now [[1,1],
# [2,2]] myHashMap.put(2, 1); // The map is now [[1,1], [2,1]] (i.e., update the
# existing value) myHashMap.get(2);    // return 1, The map is now [[1,1], [2,1]]
# myHashMap.remove(2); // remove the mapping for 2, The map is now [[1,1]]
# myHashMap.get(2);    // return -1 (i.e., not found), The map is now [[1,1]]
#
#
#
# Constraints:
#
#
# 0 <= key, value <= 106 At most 104 calls will be made to put, get, and remove.
#

class MyHashMap:
    def __init__(self):
        # Initialize an array to store key-value pairs.
        # The array size is 1000001 to accommodate keys in the range [0, 1000000].
        # We use -1 as a default value to indicate that a key has no associated value.
        self.array = [-1] * 1000001

    def put(self, key: int, value: int) -> None:
        # Inserts a (key, value) pair into the HashMap.
        # If the key already exists, it updates the corresponding value.
        # Directly assigns the value to the index corresponding to the key.
        self.array[key] = value

    def get(self, key: int) -> int:
        # Retrieves the value associated with the given key.
        # If the key is not found (i.e., value is still -1), return -1.
        if self.array[key] == -1:
            return -1
        else:
            return self.array[key]

    def remove(self, key: int) -> None:
        # Removes the key and its corresponding value from the HashMap.
        # This is done by resetting the value at the key's index to -1.
        self.array[key] = -1

        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)