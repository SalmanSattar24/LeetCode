# # 547 - Number of Provinces
#
# Difficulty: Medium
#
# There are n cities. Some of them are connected, while some are not. If city a is
# connected directly with city b, and city b is connected directly with city c,
# then city a is connected indirectly with city c.
#
# A province is a group of directly or indirectly connected cities and no other
# cities outside of the group.
#
# You are given an n x n matrix isConnected where isConnected[i][j] = 1 if the ith
# city and the jth city are directly connected, and isConnected[i][j] = 0
# otherwise.
#
# Return the total number of provinces.
#
#
# Example 1:
#
#
# Input: isConnected = [[1,1,0],[1,1,0],[0,0,1]] Output: 2
#
#
# Example 2:
#
#
# Input: isConnected = [[1,0,0],[0,1,0],[0,0,1]] Output: 3
#
#
#
# Constraints:
#
#
# 1 <= n <= 200 n == isConnected.length n == isConnected[i].length
# isConnected[i][j] is 1 or 0. isConnected[i][i] == 1 isConnected[i][j] ==
# isConnected[j][i]
#

class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        N = len(isConnected)
        root = [i for i in range(N)]
        rank = [1] * N

        def find(node):
            """
            Find the root of the tree containing node.
            
            Args:
            node (int): Node index.
            
            Returns:
            int: Root node index.
            """

            while root[node] != node:
                # optional path compression
                root[node] = root[root[node]]
                # set node to the root of the node
                node = root[node]
            
            # return the root 
            return node
            
        def union(n1, n2):
            """
            Merge the trees containing n1 and n2.
            
            Args:
            n1 (int): Node index.
            n2 (int): Node index.
            
            Returns:
            int: 1 if merged, 0 if already connected.
            """
            # find the roots of both nodes
            root1, root2 = find(n1), find(n2)

            if root1 == root2:
                return 0
            
            if rank[root1] > rank[root2]:
                # set the root of root2 to root of root1
                root[root2] = root1
                # add the rank of root2 to rank of root1, 
                # becasue root1 now owns all the children of root2 
                rank[root1] += rank[root2]
            
            else:
                # set the root of root1 to root of root2
                root[root1] = root2
                # add the rank of root1 to rank of root2, 
                # becasue root2 now owns all the children of root1 
                rank[root2] += rank[root1]
            
            return 1
        
        num_provinces = N

        # iterete over the matrix and call union on each pair of nodes
        for r in range(N):
            for c in range(r + 1, N):

                # if r == c then we are calling union on the same node
                # if two nodes are not connected don't call union
                if isConnected[r][c] == 1:
                    num_provinces -= union(r, c)
                
        
        return num_provinces