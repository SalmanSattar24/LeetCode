# # 2403 - Count Unreachable Pairs of Nodes in an Undirected Graph
#
# Difficulty: Medium
#
# You are given an integer n. There is an undirected graph with n nodes, numbered
# from 0 to n - 1. You are given a 2D integer array edges where edges[i] = [ai,
# bi] denotes that there exists an undirected edge connecting nodes ai and bi.
#
# Return the number of pairs of different nodes that are unreachable from each
# other.
#
#
# Example 1:
#
#
# Input: n = 3, edges = [[0,1],[0,2],[1,2]] Output: 0 Explanation: There are no
# pairs of nodes that are unreachable from each other. Therefore, we return 0.
#
#
# Example 2:
#
#
# Input: n = 7, edges = [[0,2],[0,5],[2,4],[1,6],[5,4]] Output: 14 Explanation:
# There are 14 pairs of nodes that are unreachable from each other: [[0,1],[0,3],[
# 0,6],[1,2],[1,3],[1,4],[1,5],[2,3],[2,6],[3,4],[3,5],[3,6],[4,6],[5,6]].
# Therefore, we return 14.
#
#
#
# Constraints:
#
#
# 1 <= n <= 105 0 <= edges.length <= 2 * 105 edges[i].length == 2 0 <= ai, bi < n
# ai != bi There are no repeated edges.
#

class Solution:
    def countPairs(self, n: int, edges: List[List[int]]) -> int:
        # Initialize the parent array where each element is its own parent
        parent = list(range(n))
        # Initialize the rank array to keep track of the tree depth
        rank = [1] * n

        # Find function with path compression
        def find(node):
            p = parent[node]
            # Path compression: make the parent of p point to the root
            while p != parent[p]:
                parent[p] = parent[parent[p]]
                p = parent[p]
            return p

        # Union function with union by rank
        def union(n1, n2):
            # Find the roots of the elements
            pn1, pn2 = find(n1), find(n2)
            # If they are already in the same set, do nothing
            if pn1 == pn2:
                return
            # Union by rank: attach the smaller tree under the larger tree
            if rank[pn1] > rank[pn2]:
                parent[pn2] = pn1
            elif rank[pn2] > rank[pn1]:
                parent[pn1] = pn2
            else:
                parent[pn2] = pn1
                rank[pn1] += 1

        # Perform union operation for each edge
        for n1, n2 in edges:
            union(n1, n2)

        # Find the unique roots of all nodes
        unique_roots = set(find(i) for i in range(n))

        # Count the size of each connected component
        component_sizes = {}
        for i in range(n):
            root = find(i)
            if root not in component_sizes:
                component_sizes[root] = 0
            component_sizes[root] += 1

        # Calculate the total number of pairs of nodes
        total_pairs = n * (n - 1) // 2
        # Calculate the number of reachable pairs within each component
        reachable_pairs = sum(size * (size - 1) // 2 for size in component_sizes.values())
        # Calculate the number of unreachable pairs
        unreachable_pairs = total_pairs - reachable_pairs

        return unreachable_pairs