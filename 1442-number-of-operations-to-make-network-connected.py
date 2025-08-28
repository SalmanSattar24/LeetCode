# # 1442 - Number of Operations to Make Network Connected
#
# Difficulty: Medium
#
# There are n computers numbered from 0 to n - 1 connected by ethernet cables
# connections forming a network where connections[i] = [ai, bi] represents a
# connection between computers ai and bi. Any computer can reach any other
# computer directly or indirectly through the network.
#
# You are given an initial computer network connections. You can extract certain
# cables between two directly connected computers, and place them between any pair
# of disconnected computers to make them directly connected.
#
# Return the minimum number of times you need to do this in order to make all the
# computers connected. If it is not possible, return -1.
#
#
# Example 1:
#
#
# Input: n = 4, connections = [[0,1],[0,2],[1,2]] Output: 1 Explanation: Remove
# cable between computer 1 and 2 and place between computers 1 and 3.
#
#
# Example 2:
#
#
# Input: n = 6, connections = [[0,1],[0,2],[0,3],[1,2],[1,3]] Output: 2
#
#
# Example 3:
#
#
# Input: n = 6, connections = [[0,1],[0,2],[0,3],[1,2]] Output: -1 Explanation:
# There are not enough cables.
#
#
#
# Constraints:
#
#
# 1 <= n <= 105 1 <= connections.length <= min(n * (n - 1) / 2, 105)
# connections[i].length == 2 0 <= ai, bi < n ai != bi There are no repeated
# connections. No two computers are connected by more than one cable.
#

from typing import List

class Solution:
    def makeConnected(self, n: int, connections: List[List[int]]) -> int:
        """
        Calculates the minimum number of operations to make all computers connected.

        You are given n computers and a list of connections. You can either directly
        connect two computers using a cable, or you can take two separately connected
        components and connect them with one cable.

        Return the minimum number of cables needed to connect all the computers such
        that there is only one network. If it's not possible, return -1.

        Args:
            n (int): The number of computers.
            connections (List[List[int]]): A list of connections, where each connection
                                         is a list [u, v] representing a direct cable
                                         between computer u and computer v.

        Returns:
            int: The minimum number of additional cables needed to connect all computers,
                 or -1 if it's not possible.
        """

        # Initialize the parent array for the Disjoint Set Union (DSU) data structure.
        # Initially, each computer is in its own separate set (parent of i is i).
        parent = [i for i in range(n)]

        # Initialize the rank array for DSU, used for optimizing the union operation.
        # Initially, the rank of each set is 1.
        rank = [1] * n

        def find(node: int) -> int:
            """
            Finds the representative (root) of the set to which the 'node' belongs
            using path compression for optimization.

            Args:
                node (int): The computer (node) to find the representative for.

            Returns:
                int: The representative (root) of the set containing the 'node'.
            """
            # 'res' starts as the 'node' itself.
            res = node

            # Traverse up the 'parent' array until the root of the set is found.
            # The root is the node whose parent is itself (parent[res] == res).
            while parent[res] != res:
                # Path compression: While traversing, update the parent of the current node
                # to be the grandparent of the current node. This flattens the tree and
                # makes future 'find' operations faster.
                parent[res] = parent[parent[res]]
                res = parent[res]

            # Return the representative (root) of the set.
            return res

        def union(n1: int, n2: int) -> int:
            """
            Merges the sets containing computers 'n1' and 'n2' if they belong to different sets
            using union by rank for optimization.

            Args:
                n1 (int): The first computer.
                n2 (int): The second computer.

            Returns:
                int: 1 if the sets were merged, 0 otherwise (if they were already in the same set).
            """
            # 'nonlocal cables': Allows modification of the 'cables' variable in the outer scope.
            nonlocal cables

            # Find the representatives (roots) of the sets containing 'n1' and 'n2'.
            p1 = find(n1)
            p2 = find(n2)

            # If the representatives are the same, 'n1' and 'n2' are already in the same
            # connected component. This connection is redundant, so we increment 'cables'
            # and return 0 (no new component formed).
            if p1 == p2:
                cables += 1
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

            # Return 1 indicating that the two sets were successfully merged, reducing the
            # number of connected components by one.
            return 1

        # 'cables' variable to keep track of the number of redundant connections
        # (connections between computers already in the same component).
        cables = 0

        # Iterate through each connection in the input 'connections' list.
        for e1, e2 in connections:
            # For each connection (edge) between computers e1 and e2, perform the 'union'
            # operation to merge their sets if they are not already in the same set.
            union(e1, e2)

        # 'components' variable to count the number of connected components remaining
        # after processing all the existing connections.
        components = 0

        # Iterate through all the computers (from 0 to n-1).
        for i in range(n):
            # If the parent of a computer is itself, it means this computer is the
            # representative (root) of its connected component. By counting these roots,
            # we find the total number of connected components.
            if parent[i] == i:
                components += 1

        # The number of additional cables needed to connect all 'components' into a single
        # network is equal to the number of components minus 1 (components - 1).
        # We can only use the redundant 'cables' we have to make these connections.
        if cables >= components - 1:
            # If we have enough redundant cables, the minimum number of additional cables
            # needed is the number of components minus 1.
            return components - 1
        else:
            # If we don't have enough redundant cables, it's impossible to connect all
            # the computers into a single network.
            return -1