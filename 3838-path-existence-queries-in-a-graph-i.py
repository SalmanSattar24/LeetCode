# # 3838 - Path Existence Queries in a Graph I
#
# Difficulty: Medium
#
# You are given an integer n representing the number of nodes in a graph, labeled
# from 0 to n - 1.
#
# You are also given an integer array nums of length n sorted in non-decreasing
# order, and an integer maxDiff.
#
# An undirected edge exists between nodes i and j if the absolute difference
# between nums[i] and nums[j] is at most maxDiff (i.e., |nums[i] - nums[j]| <=
# maxDiff).
#
# You are also given a 2D integer array queries. For each queries[i] = [ui, vi],
# determine whether there exists a path between nodes ui and vi.
#
# Return a boolean array answer, where answer[i] is true if there exists a path
# between ui and vi in the ith query and false otherwise.
#
#
# Example 1:
#
#
# Input: n = 2, nums = [1,3], maxDiff = 1, queries = [[0,0],[0,1]]
#
# Output: [true,false]
#
# Explanation:
#
#
# Query [0,0]: Node 0 has a trivial path to itself. Query [0,1]: There is no edge
# between Node 0 and Node 1 because |nums[0] - nums[1]| = |1 - 3| = 2, which is
# greater than maxDiff. Thus, the final answer after processing all the queries is
# [true, false].
#
#
#
# Example 2:
#
#
# Input: n = 4, nums = [2,5,6,8], maxDiff = 2, queries = [[0,1],[0,2],[1,3],[2,3]]
#
# Output: [false,false,true,true]
#
# Explanation:
#
# The resulting graph is:
#
#
#
#
# Query [0,1]: There is no edge between Node 0 and Node 1 because |nums[0] -
# nums[1]| = |2 - 5| = 3, which is greater than maxDiff. Query [0,2]: There is no
# edge between Node 0 and Node 2 because |nums[0] - nums[2]| = |2 - 6| = 4, which
# is greater than maxDiff. Query [1,3]: There is a path between Node 1 and Node 3
# through Node 2 since |nums[1] - nums[2]| = |5 - 6| = 1 and |nums[2] - nums[3]| =
# |6 - 8| = 2, both of which are within maxDiff. Query [2,3]: There is an edge
# between Node 2 and Node 3 because |nums[2] - nums[3]| = |6 - 8| = 2, which is
# equal to maxDiff. Thus, the final answer after processing all the queries is
# [false, false, true, true].
#
#
#
#
# Constraints:
#
#
# 1 <= n == nums.length <= 105 0 <= nums[i] <= 105 nums is sorted in non-
# decreasing order. 0 <= maxDiff <= 105 1 <= queries.length <= 105 queries[i] ==
# [ui, vi] 0 <= ui, vi < n
#

from typing import List

class Solution:
    def pathExistenceQueries(self, n: int, nums: List[int], maxDiff: int, queries: List[List[int]]) -> List[bool]:
        """
        Answers path existence queries between nodes in a graph implicitly defined by the 'nums' array
        and 'maxDiff'. An edge exists between adjacent indices i and i+1 if the absolute difference
        between nums[i] and nums[i+1] is less than or equal to maxDiff.

        Args:
            n (int): The number of nodes in the graph (same as the length of 'nums').
            nums (List[int]): An array of integers representing values associated with each node.
            maxDiff (int): The maximum absolute difference allowed between values of adjacent nodes
                             for an edge to exist between them.
            queries (List[List[int]]): A list of queries, where each query is a list [u, v] representing
                                     two nodes for which we need to determine if a path exists between them.

        Returns:
            List[bool]: A list of boolean values, where the i-th value is True if a path exists
                          between the nodes in the i-th query, and False otherwise.
        """

        # Initialize the parent array for the Disjoint Set Union (DSU) data structure.
        # Initially, each node is in its own separate set (parent of i is i).
        parent = [i for i in range(n)]

        # Initialize the rank array for DSU, used for optimizing the union operation.
        # Initially, the rank of each set is 1.
        rank = [1] * n

        def find(node: int) -> int:
            """
            Finds the representative (root) of the set to which the 'node' belongs
            using path compression for optimization.

            Args:
                node (int): The node for which to find the representative.

            Returns:
                int: The representative (root) of the set containing the 'node'.
            """
            # 'res' starts as the 'node' itself.
            res = node

            # Traverse up the 'parent' array until the root of the set is found.
            # The root is the node whose parent is itself (res == parent[res]).
            while res != parent[res]:
                # Path compression: While traversing, update the parent of the current node
                # to be the grandparent of the current node. This flattens the tree and
                # makes future 'find' operations faster.
                parent[res] = parent[parent[res]]
                res = parent[res]

            # Return the representative (root) of the set.
            return res

        def union(n1: int, n2: int) -> int:
            """
            Merges the sets containing nodes 'n1' and 'n2' if they belong to different sets
            using union by rank for optimization.

            Args:
                n1 (int): The first node.
                n2 (int): The second node.

            Returns:
                int: 1 if the sets were merged, 0 otherwise (if they were already in the same set).
            """
            # Find the representatives (roots) of the sets containing 'n1' and 'n2'.
            p1 = find(n1)
            p2 = find(n2)

            # If the representatives are the same, the nodes are already in the same set,
            # so no union is needed.
            if p1 == p2:
                return 0

            # Union by rank: Attach the tree with the smaller rank under the root
            # of the tree with the larger rank to keep the tree structure relatively flat.
            if rank[p2] > rank[p1]:
                # If the rank of the set containing 'p2' is greater, make 'p2' the parent of 'p1'.
                parent[p1] = p2
                # Update the rank of 'p2' by adding the rank of 'p1' (since the trees are now merged).
                rank[p2] += rank[p1]
            else:
                # If the rank of the set containing 'p1' is greater than or equal to that of 'p2',
                # make 'p1' the parent of 'p2'.
                parent[p2] = p1
                # Update the rank of 'p1' by adding the rank of 'p2'.
                rank[p1] += rank[p2]

            # Return 1 indicating that the two sets were successfully merged.
            return 1

        # Iterate through the adjacent pairs of nodes in the implicitly defined graph.
        # An edge exists between index 'i' and 'i + 1' if the absolute difference
        # of their corresponding values in 'nums' is within 'maxDiff'.
        for i in range(n - 1):
            # Check if the absolute difference between the values of adjacent nodes
            # is less than or equal to the allowed maximum difference.
            if abs(nums[i] - nums[i + 1]) <= maxDiff:
                # If the condition is met, it means there's an edge between these adjacent nodes,
                # so we perform a union operation to merge their sets in the DSU structure.
                union(i, i + 1)

        # Initialize an empty list to store the results of the queries.
        res = []

        # Iterate through each query in the 'queries' list.
        for x, y in queries:
            # For each query (x, y), find the representatives (roots) of the sets
            # to which node 'x' and node 'y' belong.
            px = find(x)
            py = find(y)

            # If the representatives of 'x' and 'y' are the same, it means they belong
            # to the same connected component, and thus a path exists between them.
            if px == py:
                res.append(True)
            # If the representatives are different, 'x' and 'y' are in different
            # connected components, and no path exists between them based on the defined edges.
            else:
                res.append(False)

        # Return the list of boolean results for each query.
        return res