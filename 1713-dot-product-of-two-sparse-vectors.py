# # 1713 - Dot Product of Two Sparse Vectors
#
# Difficulty: Medium
#
# Given two sparse vectors, compute their dot product.
#
# Implement class SparseVector:
#
#
# SparseVector(nums) Initializes the object with the vector nums dotProduct(vec)
# Compute the dot product between the instance of SparseVector and vec
#
#
# A sparse vector is a vector that has mostly zero values, you should store the
# sparse vector efficiently and compute the dot product between two SparseVector.
#
# Follow up: What if only one of the vectors is sparse?
#
#
# Example 1:
#
#
# Input: nums1 = [1,0,0,2,3], nums2 = [0,3,0,4,0] Output: 8 Explanation: v1 =
# SparseVector(nums1) , v2 = SparseVector(nums2) v1.dotProduct(v2) = 1*0 + 0*3 +
# 0*0 + 2*4 + 3*0 = 8
#
#
# Example 2:
#
#
# Input: nums1 = [0,1,0,0,0], nums2 = [0,0,0,0,2] Output: 0 Explanation: v1 =
# SparseVector(nums1) , v2 = SparseVector(nums2) v1.dotProduct(v2) = 0*0 + 1*0 +
# 0*0 + 0*0 + 0*2 = 0
#
#
# Example 3:
#
#
# Input: nums1 = [0,1,0,0,2,0,0], nums2 = [1,0,0,0,3,0,4] Output: 6
#
#
#
# Constraints:
#
#
# n == nums1.length == nums2.length 1 <= n <= 10^5 0 <= nums1[i], nums2[i] <= 100
#

from typing import List

class SparseVector:
    def __init__(self, nums: List[int]):
        """
        Initialize sparse vector from array
        Store only non-zero elements in dictionary
        Time: O(n) where n is length of nums
        Space: O(k) where k is number of non-zero elements
        """
        # Dictionary to store non-zero elements: {index: value}
        self.elements = {}
        
        # Process input array
        for index, num in enumerate(nums):
            # Store only non-zero values
            if num != 0:  # Fix: 'is not' to '!='
                self.elements[index] = num
        

    def dotProduct(self, vec: 'SparseVector') -> int:
        """
        Calculate dot product with another sparse vector
        Only multiply matching non-zero indices
        Time: O(min(n1,n2)) where n1,n2 are sizes of non-zero elements
        Space: O(1) for result
        """
        # Initialize dot product sum
        result = 0
        
        # Iterate through non-zero elements of this vector
        for index, value in self.elements.items():
            # If index exists in other vector
            if index in vec.elements:
                # Add product to result
                result += value * vec.elements[index]
        
        return result

# Your SparseVector object will be instantiated and called as such:
# v1 = SparseVector(nums1)
# v2 = SparseVector(nums2)
# ans = v1.dotProduct(v2)


# Test cases:
# nums1 = [1,0,0,2,3], nums2 = [0,3,0,4,0] -> 8
# nums1 = [0,1,0,0,0], nums2 = [0,0,0,0,2] -> 0
# nums1 = [0,1,0,0,2], nums2 = [1,0,0,0,3] -> 6
