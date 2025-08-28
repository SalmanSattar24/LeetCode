# # 307 - Range Sum Query - Mutable
#
# Difficulty: Medium
#
# Given an integer array nums, handle multiple queries of the following types:
#
#
# Update the value of an element in nums. Calculate the sum of the elements of
# nums between indices left and right inclusive where left <= right.
#
#
# Implement the NumArray class:
#
#
# NumArray(int[] nums) Initializes the object with the integer array nums. void
# update(int index, int val) Updates the value of nums[index] to be val. int
# sumRange(int left, int right) Returns the sum of the elements of nums between
# indices left and right inclusive (i.e. nums[left] + nums[left + 1] + ... +
# nums[right]).
#
#
#
# Example 1:
#
#
# Input ["NumArray", "sumRange", "update", "sumRange"] [[[1, 3, 5]], [0, 2], [1,
# 2], [0, 2]] Output [null, 9, null, 8]
#
# Explanation NumArray numArray = new NumArray([1, 3, 5]); numArray.sumRange(0,
# 2); // return 1 + 3 + 5 = 9 numArray.update(1, 2);   // nums = [1, 2, 5]
# numArray.sumRange(0, 2); // return 1 + 2 + 5 = 8
#
#
#
# Constraints:
#
#
# 1 <= nums.length <= 3 * 104 -100 <= nums[i] <= 100 0 <= index < nums.length -100
# <= val <= 100 0 <= left <= right < nums.length At most 3 * 104 calls will be
# made to update and sumRange.
#

class SegmentTree:
    def __init__(self, val, left_range, right_range):
        # Initialize a segment tree node with:
        self.sum = val          # Sum of elements in this node's range
        self.left = None        # Left child pointer
        self.right = None       # Right child pointer
        self.left_range = left_range    # Start index of range this node covers
        self.right_range = right_range  # End index of range this node covers
    
    @classmethod
    def _build(cls, nums, left_range, right_range):
        # Base case: leaf node (range of size 1)
        if left_range == right_range:
            # Create node with single value from nums array
            return cls(nums[left_range], left_range, right_range)
        
        # Find middle point to divide range
        mid = (left_range + right_range) // 2
        
        # Create current node
        root = cls(0, left_range, right_range)
        
        # Recursively build left subtree [left_range, mid]
        root.left = cls._build(nums, left_range, mid)
        # Recursively build right subtree [mid+1, right_range]
        root.right = cls._build(nums, mid + 1, right_range)

        # Current node's sum is sum of its children
        root.sum = root.left.sum + root.right.sum
        return root
    
    def _update(self, index, val):
        # Base case: leaf node (found target index)
        if self.left_range == self.right_range:
            self.sum = val
            return

        mid = (self.left_range + self.right_range) // 2

        # Recursively update appropriate child
        if index > mid:
            # Target index in right subtree
            self.right._update(index, val)
        else:
            # Target index in left subtree
            self.left._update(index, val)

        # Update current node's sum after child update
        self.sum = self.left.sum + self.right.sum
    
    def _range_sum(self, left_range, right_range):
        # Complete overlap case
        if self.left_range == left_range and self.right_range == right_range:
            return self.sum
        
        mid = (self.left_range + self.right_range) // 2

        # Three cases for partial overlap:
        if left_range > mid:
            # Query range completely in right subtree
            return self.right._range_sum(left_range, right_range)
        elif right_range <= mid:
            # Query range completely in left subtree
            return self.left._range_sum(left_range, right_range)
        else:
            # Query range spans both subtrees
            return (
                self.left._range_sum(left_range, mid) + 
                self.right._range_sum(mid + 1, right_range)
            )

class NumArray:
    def __init__(self, nums: List[int]):
        # Handle empty array case
        if not nums:
            return 
        
        # Build segment tree from input array
        self.root = SegmentTree._build(nums, 0, len(nums) - 1)

    def update(self, index: int, val: int) -> None:
        # Update value at index and recalculate affected sums
        self.root._update(index, val)

    def sumRange(self, left: int, right: int) -> int:
        # Query sum of range [left, right]
        return self.root._range_sum(left, right)

"""
Time Complexities:
- Build: O(n) - must process all n elements
- Update: O(log n) - traverses tree height
- Query: O(log n) - traverses tree height
Space Complexity: O(n) - for all tree nodes

The tree structure allows us to:
1. Build a binary tree where each node stores sum of its range
2. Update single elements in O(log n) by following path to leaf
3. Query ranges in O(log n) by combining partial ranges
"""