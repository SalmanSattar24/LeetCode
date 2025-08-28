# # 310 - Minimum Height Trees
#
# Difficulty: Medium
#
# A tree is an undirected graph in which any two vertices are connected by exactly
# one path. In other words, any connected graph without simple cycles is a tree.
#
# Given a tree of n nodes labelled from 0 to n - 1, and an array of n - 1 edges
# where edges[i] = [ai, bi] indicates that there is an undirected edge between the
# two nodes ai and bi in the tree, you can choose any node of the tree as the
# root. When you select a node x as the root, the result tree has height h. Among
# all possible rooted trees, those with minimum height (i.e. min(h))  are called
# minimum height trees (MHTs).
#
# Return a list of all MHTs' root labels. You can return the answer in any order.
#
# The height of a rooted tree is the number of edges on the longest downward path
# between the root and a leaf.
#
#
# Example 1:
#
#
# Input: n = 4, edges = [[1,0],[1,2],[1,3]] Output: [1] Explanation: As shown, the
# height of the tree is 1 when the root is the node with label 1 which is the only
# MHT.
#
#
# Example 2:
#
#
# Input: n = 6, edges = [[3,0],[3,1],[3,2],[3,4],[5,4]] Output: [3,4]
#
#
#
# Constraints:
#
#
# 1 <= n <= 2 * 104 edges.length == n - 1 0 <= ai, bi < n ai != bi All the pairs
# (ai, bi) are distinct. The given input is guaranteed to be a tree and there will
# be no repeated edges.
#

class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        # Special case: if there's only one node, it's the root of the MHT
        if n == 1:
            return [0]

        # Build the graph using an adjacency list
        adj = defaultdict(list)
        for n1, n2 in edges:
            # Add the edge to the adjacency list
            adj[n1].append(n2)
            adj[n2].append(n1)

        # Initialize the first layer of leaves
        leaves = deque()
        for node in range(n):
            # A leaf has only one connection
            if len(adj[node]) == 1:
                leaves.append(node)
        
        # Number of remaining nodes to process
        remaining_nodes = n
        
        # Trim the leaves until we reach the centroids
        while remaining_nodes > 2:
            # Number of current leaves
            leaves_count = len(leaves)
            # Reduce the count of remaining nodes
            remaining_nodes -= leaves_count
            
            # Process all current leaves
            for _ in range(leaves_count):
                # Remove a leaf
                leaf = leaves.popleft()
                # The only neighbor left for the leaf node
                neighbor = adj[leaf].pop()
                # Remove the leaf from its neighbor's list
                adj[neighbor].remove(leaf)
                
                # If the neighbor becomes a leaf, add it to the leaves deque
                if len(adj[neighbor]) == 1:
                    leaves.append(neighbor)
        
        # The remaining nodes are the centroids of the graph
        return list(leaves)
