# # 1249 - Snapshot Array
#
# Difficulty: Medium
#
# Implement a SnapshotArray that supports the following interface:
#
#
# SnapshotArray(int length) initializes an array-like data structure with the
# given length. Initially, each element equals 0. void set(index, val) sets the
# element at the given index to be equal to val. int snap() takes a snapshot of
# the array and returns the snap_id: the total number of times we called snap()
# minus 1. int get(index, snap_id) returns the value at the given index, at the
# time we took the snapshot with the given snap_id
#
#
#
# Example 1:
#
#
# Input: ["SnapshotArray","set","snap","set","get"] [[3],[0,5],[],[0,6],[0,0]]
# Output: [null,null,0,null,5] Explanation: SnapshotArray snapshotArr = new
# SnapshotArray(3); // set the length to be 3 snapshotArr.set(0,5);  // Set
# array[0] = 5 snapshotArr.snap();  // Take a snapshot, return snap_id = 0
# snapshotArr.set(0,6); snapshotArr.get(0,0);  // Get the value of array[0] with
# snap_id = 0, return 5
#
#
# Constraints:
#
#
# 1 <= length <= 5 * 104 0 <= index < length 0 <= val <= 109 0 <= snap_id < (the
# total number of times we call snap()) At most 5 * 104 calls will be made to set,
# snap, and get.
#

import bisect

class SnapshotArray:

    def __init__(self, length: int):
        # Store snapshots as lists of tuples [(snap_id, value)] for each index
        self.snaps = [[(0, 0)] for _ in range(length)]
        self.num_snap = 0

    def set(self, index: int, val: int) -> None:
        # If the current snapshot already has a value, update it; otherwise, append a new one
        if self.snaps[index][-1][0] == self.num_snap:
            self.snaps[index][-1] = (self.num_snap, val)
        else:
            self.snaps[index].append((self.num_snap, val))

    def snap(self) -> int:
        self.num_snap += 1
        return self.num_snap - 1

    def get(self, index: int, snap_id: int) -> int:
        # Use binary search to find the largest snap_id <= the requested snap_id
        snaps_list = self.snaps[index]
        i = bisect.bisect_right(snaps_list, (snap_id, float('inf'))) - 1
        return snaps_list[i][1]



# Your SnapshotArray object will be instantiated and called as such:
# obj = SnapshotArray(length)
# obj.set(index,val)
# param_2 = obj.snap()
# param_3 = obj.get(index,snap_id)