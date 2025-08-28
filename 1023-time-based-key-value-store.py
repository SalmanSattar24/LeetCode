# # 1023 - Time Based Key-Value Store
#
# Difficulty: Medium
#
# Design a time-based key-value data structure that can store multiple values for
# the same key at different time stamps and retrieve the key's value at a certain
# timestamp.
#
# Implement the TimeMap class:
#
#
# TimeMap() Initializes the object of the data structure. void set(String key,
# String value, int timestamp) Stores the key key with the value value at the
# given time timestamp. String get(String key, int timestamp) Returns a value such
# that set was called previously, with timestamp_prev <= timestamp. If there are
# multiple such values, it returns the value associated with the largest
# timestamp_prev. If there are no values, it returns "".
#
#
#
# Example 1:
#
#
# Input ["TimeMap", "set", "get", "get", "set", "get", "get"] [[], ["foo", "bar",
# 1], ["foo", 1], ["foo", 3], ["foo", "bar2", 4], ["foo", 4], ["foo", 5]] Output
# [null, null, "bar", "bar", null, "bar2", "bar2"]
#
# Explanation TimeMap timeMap = new TimeMap(); timeMap.set("foo", "bar", 1);  //
# store the key "foo" and value "bar" along with timestamp = 1. timeMap.get("foo",
# 1);         // return "bar" timeMap.get("foo", 3);         // return "bar",
# since there is no value corresponding to foo at timestamp 3 and timestamp 2,
# then the only value is at timestamp 1 is "bar". timeMap.set("foo", "bar2", 4);
# // store the key "foo" and value "bar2" along with timestamp = 4.
# timeMap.get("foo", 4);         // return "bar2" timeMap.get("foo", 5);
# // return "bar2"
#
#
#
# Constraints:
#
#
# 1 <= key.length, value.length <= 100 key and value consist of lowercase English
# letters and digits. 1 <= timestamp <= 107 All the timestamps timestamp of set
# are strictly increasing. At most 2 * 105 calls will be made to set and get.
#

class TimeMap:

    def __init__(self):
        # Initialize the store as a dictionary to hold key-value pairs
        # Each key maps to a list of [value, timestamp] pairs
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        # If the key is not already in the store, initialize it with an empty list
        if key not in self.store:
            self.store[key] = []
        
        # Append the [value, timestamp] pair to the list associated with the key
        self.store[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        # If the key is not in the store, return an empty string
        if key not in self.store:
            return ""
        
        # Initialize the result as an empty string
        res = ""
        # Get the list of [value, timestamp] pairs associated with the key
        values = self.store.get(key)
        # Initialize the binary search boundaries
        l, r = 0, len(values) - 1

        # Perform binary search to find the value with the largest timestamp <= given timestamp
        while l <= r:
            # Calculate the middle index
            m = (l + r) // 2

            # If the timestamp at the middle index is less than or equal to the given timestamp
            if values[m][1] <= timestamp:
                # Update the result with the value at the middle index
                res = values[m][0]
                # Move the left boundary to the right to search for a larger timestamp
                l = m + 1
            else:
                # Move the right boundary to the left to search for a smaller timestamp
                r = m - 1
        
        # Return the result
        return res

# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key, value, timestamp)
# param_2 = obj.get(key, timestamp)