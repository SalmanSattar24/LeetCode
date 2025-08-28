# # 278 - First Bad Version
#
# Difficulty: Easy
#
# You are a product manager and currently leading a team to develop a new product.
# Unfortunately, the latest version of your product fails the quality check. Since
# each version is developed based on the previous version, all the versions after
# a bad version are also bad.
#
# Suppose you have n versions [1, 2, ..., n] and you want to find out the first
# bad one, which causes all the following ones to be bad.
#
# You are given an API bool isBadVersion(version) which returns whether version is
# bad. Implement a function to find the first bad version. You should minimize the
# number of calls to the API.
#
#
# Example 1:
#
#
# Input: n = 5, bad = 4 Output: 4 Explanation: call isBadVersion(3) -> false call
# isBadVersion(5) -> true call isBadVersion(4) -> true Then 4 is the first bad
# version.
#
#
# Example 2:
#
#
# Input: n = 1, bad = 1 Output: 1
#
#
#
# Constraints:
#
#
# 1 <= bad <= n <= 231 - 1
#

# Binary search to find first bad version in a sequence of versions
# Uses API isBadVersion() that returns True if version is bad

class Solution:
    def firstBadVersion(self, n: int) -> int:
        """
        Find first bad version using binary search
        Time: O(log n) - binary search
        Space: O(1) - only uses pointers
        """
        left, right = 0, n  # Search range
        first_bad = None    # Track earliest bad version found

        while left <= right:
            # Calculate midpoint without overflow
            mid = (left + right) // 2

            if not isBadVersion(mid):
                # Mid version is good
                # First bad must be after mid
                left = mid + 1
            
            else:
                # Mid version is bad
                # Track it as potential first bad
                first_bad = mid
                # But keep searching left half
                # for earlier bad version
                right = mid - 1
        
        return first_bad

# Algorithm explanation:
# 1. Uses binary search to minimize API calls
# 2. When bad version found:
#    - Save it as potential first bad
#    - Keep searching left half for earlier bad
# 3. When good version found:
#    - First bad must be after it
#    - Search right half
#
# Example: n=5, first bad=4
# [G,G,G,B,B] (G=Good, B=Bad)
# mid=2: Good -> search right
# mid=4: Bad -> save 4, search left
# mid=3: Bad -> save 3, search left
# mid=2: Good -> search right
# Returns 3 as first bad version

# Test cases:
# n=5, bad=4 -> 4
# n=1, bad=1 -> 1
# n=3, bad=1 -> 1