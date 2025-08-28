# # 1720 - Crawler Log Folder
#
# Difficulty: Easy
#
# The Leetcode file system keeps a log each time some user performs a change
# folder operation.
#
# The operations are described below:
#
#
# "../" : Move to the parent folder of the current folder. (If you are already in
# the main folder, remain in the same folder). "./" : Remain in the same folder.
# "x/" : Move to the child folder named x (This folder is guaranteed to always
# exist).
#
#
# You are given a list of strings logs where logs[i] is the operation performed by
# the user at the ith step.
#
# The file system starts in the main folder, then the operations in logs are
# performed.
#
# Return the minimum number of operations needed to go back to the main folder
# after the change folder operations.
#
#
# Example 1:
#
#
#
#
# Input: logs = ["d1/","d2/","../","d21/","./"] Output: 2 Explanation: Use this
# change folder operation "../" 2 times and go back to the main folder.
#
#
# Example 2:
#
#
#
#
# Input: logs = ["d1/","d2/","./","d3/","../","d31/"] Output: 3
#
#
# Example 3:
#
#
# Input: logs = ["d1/","../","../","../"] Output: 0
#
#
#
# Constraints:
#
#
# 1 <= logs.length <= 103 2 <= logs[i].length <= 10 logs[i] contains lowercase
# English letters, digits, '.', and '/'. logs[i] follows the format described in
# the statement. Folder names consist of lowercase English letters and digits.
#

class Solution:
    def minOperations(self, logs: List[str]) -> int:
        """
        Calculates the minimum number of operations to go back to the main folder after
        performing a series of operations given in the logs.

        The possible operations are:
        - "./": Stay in the current folder.
        - "../": Move to the parent folder.
        - "x/": Move to the subfolder named "x".

        Args:
            logs (List[str]): A list of strings representing the operations performed.

        Returns:
            int: The minimum number of operations to return to the main folder.
                 A positive value indicates being in a subfolder, and 0 indicates being in the main folder.
        """

        # Initialize a variable 'res' to keep track of the current depth relative to the main folder.
        # 0 represents the main folder. Positive values represent being in subfolders.
        res = 0

        # Iterate through each log entry in the list of logs.
        for log in logs:

            # If the log entry is "../", it means we need to move to the parent folder.
            if log == '../':
                # If we are currently in a subfolder (res > 0), moving to the parent folder decreases the depth by 1.
                if res > 0:
                    res -= 1
                # If we are already in the main folder (res == 0), "../" has no effect on the depth.

            # If the log entry is "./", it means we stay in the current folder, so the depth remains unchanged.
            elif log == './':
                pass  # No change to the 'res' variable.

            # If the log entry is a subfolder name (e.g., "folder/"), it means we move into a subfolder,
            # which increases the depth by 1.
            else:
                res += 1

        # After processing all the log entries, the value of 'res' represents the minimum number of
        # operations (moves to the parent folder) needed to return to the main folder.
        return res