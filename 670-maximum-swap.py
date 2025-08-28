# # 670 - Maximum Swap
#
# Difficulty: Medium
#
# You are given an integer num. You can swap two digits at most once to get the
# maximum valued number.
#
# Return the maximum valued number you can get.
#
#
# Example 1:
#
#
# Input: num = 2736 Output: 7236 Explanation: Swap the number 2 and the number 7.
#
#
# Example 2:
#
#
# Input: num = 9973 Output: 9973 Explanation: No swap.
#
#
#
# Constraints:
#
#
# 0 <= num <= 108
#

class Solution:
    def maximumSwap(self, num: int) -> int:
        """
        Find maximum number possible with one digit swap
        Time: O(n) where n is number of digits
        Space: O(n) for storage arrays
        """
        # Convert number to list of digits for manipulation
        num_str = list(str(num))
        n = len(num_str)
        
        # Array to store index of maximum digit to the right
        # For each position i, stores index of largest digit
        # that appears to the right of i
        max_right_index = [0] * n
        
        # Initialize rightmost position
        max_right_index[n - 1] = n - 1
        
        # Build max_right_index array from right to left
        for i in range(n - 2, -1, -1):
            # If current digit larger than previous max
            if num_str[i] > num_str[max_right_index[i + 1]]:
                # Current position becomes new max
                max_right_index[i] = i
            else:
                # Keep previous max position
                max_right_index[i] = max_right_index[i + 1]
        
        # Find position to swap
        for i in range(n):
            # If current digit smaller than max digit to right
            if num_str[i] < num_str[max_right_index[i]]:
                # Swap digits to get larger number
                num_str[i], num_str[max_right_index[i]] = \
                    num_str[max_right_index[i]], num_str[i]
                # Convert back to integer and return
                return int(''.join(num_str))
        
        # No swap needed - return original number
        return num

# Test cases:
# 2736 -> 7236
# 9973 -> 9973
# 98368 -> 98863