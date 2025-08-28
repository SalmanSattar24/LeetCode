# # 2201 - Valid Arrangement of Pairs
#
# Difficulty: Hard
#
# You are given a 0-indexed 2D integer array pairs where pairs[i] = [starti,
# endi]. An arrangement of pairs is valid if for every index i where 1 <= i <
# pairs.length, we have endi-1 == starti.
#
# Return any valid arrangement of pairs.
#
# Note: The inputs will be generated such that there exists a valid arrangement of
# pairs.
#
#
# Example 1:
#
#
# Input: pairs = [[5,1],[4,5],[11,9],[9,4]] Output: [[11,9],[9,4],[4,5],[5,1]]
# Explanation: This is a valid arrangement since endi-1 always equals starti. end0
# = 9 == 9 = start1 end1 = 4 == 4 = start2 end2 = 5 == 5 = start3
#
#
# Example 2:
#
#
# Input: pairs = [[1,3],[3,2],[2,1]] Output: [[1,3],[3,2],[2,1]] Explanation: This
# is a valid arrangement since endi-1 always equals starti. end0 = 3 == 3 = start1
# end1 = 2 == 2 = start2 The arrangements [[2,1],[1,3],[3,2]] and
# [[3,2],[2,1],[1,3]] are also valid.
#
#
# Example 3:
#
#
# Input: pairs = [[1,2],[1,3],[2,1]] Output: [[1,2],[2,1],[1,3]] Explanation: This
# is a valid arrangement since endi-1 always equals starti. end0 = 2 == 2 = start1
# end1 = 1 == 1 = start2
#
#
#
# Constraints:
#
#
# 1 <= pairs.length <= 105 pairs[i].length == 2 0 <= starti, endi <= 109 starti !=
# endi No two pairs are exactly the same. There exists a valid arrangement of
# pairs.
#

class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        # Step 1: Construct the graph
        graph = defaultdict(deque)  # Adjacency list representation of the graph
        in_degree = defaultdict(int)  # Dictionary to store in-degrees of nodes
        out_degree = defaultdict(int)  # Dictionary to store out-degrees of nodes
        
        # Populate the graph and degree dictionaries
        for start, end in pairs:
            graph[start].append(end)  # Add edge from start to end
            out_degree[start] += 1  # Increment out-degree of start node
            in_degree[end] += 1  # Increment in-degree of end node
        
        # Step 2: Find the starting node for Eulerian path
        start_node = pairs[0][0]  # Initialize start_node with the first node in pairs
        for node in out_degree:
            # Find a node with out-degree - in-degree == 1, which will be the start node
            if out_degree[node] - in_degree[node] == 1:
                start_node = node
                break
        
        # Step 3: Hierholzer's algorithm to find Eulerian path
        def find_eulerian_path(node):
            stack = [node]  # Initialize the stack with the starting node
            path = []  # List to store the final path
            
            while stack:
                # While the current node (top of the stack) has neighbors
                while graph[stack[-1]]:
                    next_node = graph[stack[-1]].popleft()  # Get the next neighbor and remove the edge
                    stack.append(next_node)  # Move to the neighbor by pushing it onto the stack
                # If the current node has no neighbors, add it to the path
                path.append(stack.pop())
            
            return path[::-1]  # Reverse the path to get the correct order
        
        eulerian_path = find_eulerian_path(start_node)  # Find the Eulerian path starting from start_node
        
        # Step 4: Convert the Eulerian path to the required format
        result = []
        for i in range(len(eulerian_path) - 1):
            result.append([eulerian_path[i], eulerian_path[i + 1]])  # Pair consecutive nodes in the path
        
        return result