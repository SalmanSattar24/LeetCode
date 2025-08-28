# # 1656 - Count Good Triplets
#
# Difficulty: Easy
#
# Given an array of integers arr, and three integers a, b and c. You need to find
# the number of good triplets.
#
#
#
# A triplet (arr[i], arr[j], arr[k]) is good if the following conditions are true:
#
#
#
#
#
# 0 <= i < j < k < arr.length
#
# |arr[i] - arr[j]| <= a
#
# |arr[j] - arr[k]| <= b
#
# |arr[i] - arr[k]| <= c
#
#
#
#
#
# Where |x| denotes the absolute value of x.
#
#
#
# Return the number of good triplets.
#
#
#
#
#
# Example 1:
#
#
#
#
#
# Input: arr = [3,0,1,1,9,7], a = 7, b = 2, c = 3
#
# Output: 4
#
# Explanation: There are 4 good triplets: [(3,0,1), (3,0,1), (3,1,1), (0,1,1)].
#
#
#
#
#
# Example 2:
#
#
#
#
#
# Input: arr = [1,1,2,2,3], a = 0, b = 0, c = 1
#
# Output: 0
#
# Explanation: No triplet satisfies all conditions.
#
#
#
#
#
#
#
# Constraints:
#
#
#
#
#
# 3 <= arr.length <= 100
#
# 0 <= arr[i] <= 1000
#
# 0 <= a, b, c <= 1000
#
#

class Solution:
    def countGoodTriplets(self, arr: List[int], a: int, b: int, c: int) -> int:
        """
        Counts the number of "good" triplets in the given array.

        A triplet (arr[i], arr[j], arr[k]) is considered "good" if it satisfies the following conditions:
        1.  |arr[i] - arr[j]| <= a
        2.  |arr[j] - arr[k]| <= b
        3.  |arr[i] - arr[k]| <= c

        Args:
            arr: A list of integers.
            a: An integer representing the maximum allowed difference between arr[i] and arr[j].
            b: An integer representing the maximum allowed difference between arr[j] and arr[k].
            c: An integer representing the maximum allowed difference between arr[i] and arr[k].

        Returns:
            An integer representing the number of good triplets in the array.
        """
        res = 0  # Initialize the result variable to store the count of good triplets.

        for i in range(len(arr) - 2):
            # Iterate through the array using index i, up to the third-to-last element.
            # This is because a triplet needs at least three elements.
            for j in range(i + 1, len(arr) - 1):
                # Iterate through the array using index j, starting from i + 1 and up to the
                # second-to-last element.  This ensures that j is always greater than i.
                if abs(arr[i] - arr[j]) <= a:
                    # Check the first condition: the absolute difference between arr[i] and arr[j]
                    # must be less than or equal to a.
                    for k in range(j + 1, len(arr)):
                        # Iterate through the array using index k, starting from j + 1 and up to the
                        # last element.  This ensures that k is always greater than j.
                        if abs(arr[j] - arr[k]) <= b and abs(arr[i] - arr[k]) <= c:
                            # Check the second and third conditions:
                            # - The absolute difference between arr[j] and arr[k] must be less than or
                            #   equal to b.
                            # - The absolute difference between arr[i] and arr[k] must be less than or
                            #   equal to c.
                            res += 1  # If all three conditions are met, increment the count of good
                                        # triplets.

        return res  # Return the total number of good triplets found in the array.
