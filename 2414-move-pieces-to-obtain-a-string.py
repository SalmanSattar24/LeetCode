# # 2414 - Move Pieces to Obtain a String
#
# Difficulty: Medium
#
# You are given two strings start and target, both of length n. Each string
# consists only of the characters 'L', 'R', and '_' where:
#
#
# The characters 'L' and 'R' represent pieces, where a piece 'L' can move to the
# left only if there is a blank space directly to its left, and a piece 'R' can
# move to the right only if there is a blank space directly to its right. The
# character '_' represents a blank space that can be occupied by any of the 'L' or
# 'R' pieces.
#
#
# Return true if it is possible to obtain the string target by moving the pieces
# of the string start any number of times. Otherwise, return false.
#
#
# Example 1:
#
#
# Input: start = "_L__R__R_", target = "L______RR" Output: true Explanation: We
# can obtain the string target from start by doing the following moves:
# - Move the first piece one step to the left, start becomes equal to "L___R__R_".
# - Move the last piece one step to the right, start becomes equal to "L___R___R".
# - Move the second piece three steps to the right, start becomes equal to
#   "L______RR".
# Since it is possible to get the string target from start, we return true.
#
#
# Example 2:
#
#
# Input: start = "R_L_", target = "__LR" Output: false Explanation: The 'R' piece
# in the string start can move one step to the right to obtain "_RL_". After that,
# no pieces can move anymore, so it is impossible to obtain the string target from
# start.
#
#
# Example 3:
#
#
# Input: start = "_R", target = "R_" Output: false Explanation: The piece in the
# string start can move only to the right, so it is impossible to obtain the
# string target from start.
#
#
# Constraints:
#
#
# n == start.length == target.length 1 <= n <= 105 start and target consist of the
# characters 'L', 'R', and '_'.
#

class Solution:
    def canChange(self, start: str, target: str) -> bool:
        """
        Determines if start string can be transformed to target string by moving L/R pieces.
        L can only move left, R can only move right, through empty spaces (_).
        
        Args:
            start: Initial string containing 'L', 'R', and '_'
            target: Desired final string configuration
            
        Returns:
            bool: True if transformation is possible, False otherwise
        """
        # # Remove spaces to check relative order of L and R
        # # start  = "_L__R__RL"  -> remove '_': "LRRL"
        # # target = "L_____RLR"  -> remove '_': "LRLR"
        # if start.replace('_', '') != target.replace('_', ''):
        #     return False

        # n = len(start)
        # target_index = 0  # Current position in target string we're matching against

        # # Iterate through each character in start string
        # for start_index in range(n):
        #     # Only process L and R pieces (ignore empty spaces)
        #     if start[start_index] == 'L' or start[start_index] == 'R':
        #         # Skip empty spaces in target until we find next L/R
        #         while target[target_index] == '_':
        #             target_index += 1
                
        #         # L pieces can only move left
        #         # If target position is further right than start, impossible
        #         if start[start_index] == 'L' and target_index > start_index:
        #             return False
                
        #         # R pieces can only move right
        #         # If target position is further left than start, impossible
        #         if start[start_index] == 'R' and target_index < start_index:
        #             return False
                
        #         # Move to next position in target string
        #         target_index += 1
        
        # return True
    

    def canChange(self, start: str, target: str) -> bool:
        """
        Check if start string can transform to target by moving L/R pieces through spaces.
        L can only move left, R can only move right.
        """
        n = len(start)
        # Initialize pointers for both strings
        s_idx, t_idx = 0, 0

        while s_idx < n or t_idx < n:
            # Skip spaces in start string
            while s_idx < n and start[s_idx] == "_":
                s_idx += 1
            
            # Skip spaces in target string    
            while t_idx < n and target[t_idx] == "_":
                t_idx += 1
            
            # Check if either string is exhausted
            # Both must be exhausted together for valid solution
            if s_idx == n or t_idx == n:
                return s_idx == n and t_idx == n
            
            # Validation checks:
            # 1. Pieces must match (L with L, R with R)
            # 2. L cannot move right (target_idx must not be greater)
            # 3. R cannot move left (target_idx must not be smaller)
            if (start[s_idx] != target[t_idx] or 
                (start[s_idx] == "L" and s_idx < t_idx) or
                (start[s_idx] == "R" and s_idx > t_idx)):
                return False
            
            # Move both pointers after successful match
            s_idx += 1
            t_idx += 1
            
        return True

# Test cases:
# start  = "_L__R__RL", target = "L_____RLR" -> False
# start  = "R_L_", target = "_LR_" -> False
# start  = "_R_L", target = "R_L_" -> True