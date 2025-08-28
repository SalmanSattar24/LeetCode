# # 323 - Number of Connected Components in an Undirected Graph
#
# Difficulty: Medium
#
# You have a graph of n nodes. You are given an integer n and an array edges where
# edges[i] = [ai, bi] indicates that there is an edge between ai and bi in the
# graph.
#
# Return the number of connected components in the graph.
#
#
# Example 1:
#
#
# Input: n = 5, edges = [[0,1],[1,2],[3,4]] Output: 2
#
#
# Example 2:
#
#
# Input: n = 5, edges = [[0,1],[1,2],[2,3],[3,4]] Output: 1
#
#
#
# Constraints:
#
#
# 1 <= n <= 2000 1 <= edges.length <= 5000 edges[i].length == 2 0 <= ai <= bi < n
# ai != bi There are no repeated edges.
#

from typing import List

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        """
        Counts the number of connected components in an undirected graph.

        The graph is represented by 'n' vertices and a list of 'edges', where each edge
        is a list of two integers representing the connected vertices.

        Args:
            n (int): The number of vertices in the graph.
            edges (List[List[int]]): A list of edges, where each edge is a list [u, v]
                                     indicating an undirected edge between vertices u and v.

        Returns:
            int: The total number of connected components in the graph.
        """

        # 'parent' array: This array is used to keep track of the representative (root)
        # of the set to which each vertex belongs in the Disjoint Set Union (DSU) data structure.
        # Initially, each vertex is in its own set, so the parent of vertex 'i' is 'i'.
        parent = [i for i in range(n)]

        # 'rank' array: This array is used to optimize the 'union' operation in DSU.
        # It helps in attaching the smaller tree under the root of the larger tree,
        # which reduces the depth of the trees and improves the efficiency of the 'find' operation.
        # Initially, the rank of each vertex (which is a root of its own tree) is 1.
        rank = [1] * n

        def find(n1: int) -> int:
            """
            Finds the representative (root) of the set to which vertex 'n1' belongs
            using path compression for optimization.

            Args:
                n1 (int): The vertex for which to find the representative.

            Returns:
                int: The representative (root) of the set containing 'n1'.
            """
            # 'res' initially points to the vertex 'n1'.
            res = n1

            # Traverse up the 'parent' array until the representative (root) is found.
            # The root is the node whose parent is itself (parent[res] == res).
            while parent[res] != res:
                # Path compression: While traversing, update the parent of the current node
                # to be the grandparent of the current node. This flattens the tree structure,
                # making subsequent 'find' operations faster.
                parent[res] = parent[parent[res]]
                res = parent[res]

            # Return the representative (root) of the set.
            return res

        def union(n1: int, n2: int) -> int:
            """
            Merges the sets containing vertices 'n1' and 'n2' if they belong to different sets
            using union by rank for optimization.

            Args:
                n1 (int): The first vertex.
                n2 (int): The second vertex.

            Returns:
                int: 1 if the sets containing 'n1' and 'n2' were merged, 0 otherwise
                     (if they already belonged to the same set).
            """
            # Find the representatives (roots) of the sets containing 'n1' and 'n2'.
            p1 = find(n1)
            p2 = find(n2)

            # If the representatives are the same, it means 'n1' and 'n2' are already
            # in the same connected component, so no union is needed.
            if p1 == p2:
                return 0  # Return 0 indicating no merge occurred.

            # Union by rank: Attach the tree with the smaller rank under the root
            # of the tree with the larger rank. This helps keep the tree structure flat.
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

            # Return 1 indicating that the sets were successfully merged.
            return 1

        # Initially, the number of connected components is equal to the number of vertices 'n',
        # as each vertex is in its own component.
        components = n

        # Iterate through each edge in the 'edges' list.
        for e1, e2 in edges:
            # For each edge (e1, e2), perform the 'union' operation to merge the sets
            # containing the connected vertices. If the vertices were in different components
            # (union returns 1), it means the number of connected components has decreased by one.
            components -= union(e1, e2)

        # After processing all the edges, the 'components' variable will hold the total
        # number of connected components in the graph.
        return components