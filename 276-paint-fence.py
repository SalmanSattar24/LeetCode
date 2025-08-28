# # 276 - Paint Fence
#
# Difficulty: Medium
#
# You are painting a fence of n posts with k different colors. You must paint the
# posts following these rules:
#
#
# Every post must be painted exactly one color. There cannot be three or more
# consecutive posts with the same color.
#
#
# Given the two integers n and k, return the number of ways you can paint the
# fence.
#
#
# Example 1:
#
#
# Input: n = 3, k = 2 Output: 6 Explanation: All the possibilities are shown. Note
# that painting all the posts red or all the posts green is invalid because there
# cannot be three posts in a row with the same color.
#
#
# Example 2:
#
#
# Input: n = 1, k = 1 Output: 1
#
#
# Example 3:
#
#
# Input: n = 7, k = 2 Output: 42
#
#
#
# Constraints:
#
#
# 1 <= n <= 50 1 <= k <= 105 The testcases are generated such that the answer is
# in the range [0, 231 - 1] for the given n and k.
#

class Solution:
    def numWays(self, n: int, k: int) -> int:
        """
        Calculates the number of ways to paint a fence of n posts with k colors
        such that no three or more consecutive posts have the same color.

        Args:
            n (int): The number of posts in the fence.
            k (int): The number of different colors available.

        Returns:
            int: The total number of valid ways to paint the fence.
        """

        # 'memo' is a dictionary used for memoization to store the results of
        # subproblems. The key is the number of posts, and the value is the
        # number of ways to paint that many posts according to the rules.
        memo = {}

        def backtrack(post: int) -> int:
            """
            Recursive function with memoization to calculate the number of ways
            to paint 'post' number of fences.

            Args:
                post (int): The current number of posts being considered.

            Returns:
                int: The number of valid ways to paint 'post' number of fences.
            """

            # Base case 1: If there is only one post, it can be painted with any of the k colors.
            if post == 1:
                return k

            # Base case 2: If there are two posts, the first can be painted in k ways,
            # and the second can be painted in k ways (it can be the same or different color).
            # So, there are k * k ways.
            if post == 2:
                return k * k

            # Memoization check: If the result for the current number of 'post' is already
            # in the 'memo' dictionary, we directly return the stored value to avoid
            # redundant calculations.
            if post in memo:
                return memo[post]

            # Recurrence relation:
            # The number of ways to paint 'post' posts can be derived by considering
            # the color of the last post.
            # There are two valid scenarios for the last post:
            # 1. It has a different color from the (post - 1)-th post.
            #    - The first (post - 1) posts can be painted in backtrack(post - 1) ways.
            #    - For the last post, there are (k - 1) choices of color (any color
            #      except the color of the (post - 1)-th post).
            # 2. It has the same color as the (post - 1)-th post.
            #    - In this case, the (post - 2)-th post must have had a different color
            #      from the (post - 1)-th post (to avoid three consecutive same colors).
            #    - The number of ways to paint (post - 2) posts such that the last two
            #      have different colors is part of backtrack(post - 2).
            #    - The number of ways to have 'post - 2' posts painted satisfying the condition
            #      is backtrack(post - 2). For the (post - 1)-th post, there are k choices.
            #      For the 'post'-th post to be the same as (post - 1), there's only 1 choice.
            #      However, the structure of backtrack(post - 2) already accounts for the
            #      valid colorings up to that point. The number of ways the (post - 1)-th
            #      post had a color different from (post - 2) is implicitly handled.
            #
            # A more direct way to think about it:
            # To paint 'post' posts, the last post can have a color different from the
            # (post - 1)-th post, or the same color as the (post - 1)-th post (if the
            # (post - 2)-th post had a different color).
            #
            # Number of ways where the last two are different:
            # The first (post - 1) posts can be painted in backtrack(post - 1) ways.
            # The last post has (k - 1) choices (different from the (post - 1)-th).
            #
            # Number of ways where the last two are the same:
            # The (post - 1)-th post must have had a different color from the (post - 2)-th.
            # The number of ways to paint (post - 2) posts such that the last two are different
            # is implicitly part of backtrack(post - 2). For the (post - 1)-th post, there are
            # (k - 1) choices (different from post - 2). The 'post'-th post must be the same
            # as (post - 1) (1 choice).
            #
            # Combining these gives the recurrence:
            # memo[post] = (k - 1) * (number of ways to paint (post - 1) posts)
            #             + (k - 1) * (number of ways to paint (post - 2) posts)
            # memo[post] = (k - 1) * (backtrack(post - 1) + backtrack(post - 2))

            # Calculate the number of ways using the recurrence relation and store it in memo.
            memo[post] = (k - 1) * (backtrack(post - 1) + backtrack(post - 2))

            # Return the calculated number of ways.
            return memo[post]

        # Call the backtrack function starting from the total number of posts 'n'.
        return backtrack(n)