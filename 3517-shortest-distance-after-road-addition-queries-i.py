# # 3517 - Shortest Distance After Road Addition Queries I
#
# Difficulty: Medium
#
# You are given an integer n and a 2D integer array queries.
#
# There are n cities numbered from 0 to n - 1. Initially, there is a
# unidirectional road from city i to city i + 1 for all 0 <= i < n - 1.
#
# queries[i] = [ui, vi] represents the addition of a new unidirectional road from
# city ui to city vi. After each query, you need to find the length of the
# shortest path from city 0 to city n - 1.
#
# Return an array answer where for each i in the range [0, queries.length - 1],
# answer[i] is the length of the shortest path from city 0 to city n - 1 after
# processing the first i + 1 queries.
#
#
# Example 1:
#
#
# Input: n = 5, queries = [[2,4],[0,2],[0,4]]
#
# Output: [3,2,1]
#
# Explanation:
#
#
#
# After the addition of the road from 2 to 4, the length of the shortest path from
# 0 to 4 is 3.
#
#
#
# After the addition of the road from 0 to 2, the length of the shortest path from
# 0 to 4 is 2.
#
#
#
# After the addition of the road from 0 to 4, the length of the shortest path from
# 0 to 4 is 1.
#
#
# Example 2:
#
#
# Input: n = 4, queries = [[0,3],[0,2]]
#
# Output: [1,1]
#
# Explanation:
#
#
#
# After the addition of the road from 0 to 3, the length of the shortest path from
# 0 to 3 is 1.
#
#
#
# After the addition of the road from 0 to 2, the length of the shortest path
# remains 1.
#
#
#
# Constraints:
#
#
# 3 <= n <= 500 1 <= queries.length <= 500 queries[i].length == 2 0 <=
# queries[i][0] < queries[i][1] < n 1 < queries[i][1] - queries[i][0] There are no
# repeated roads among the queries.
#

class Solution:
    def shortestDistanceAfterQueries(self, n: int, queries: List[List[int]]) -> List[int]:
        # Initialize the adjacency list for each city
        adj_list = {i: [] for i in range(n)}

        # Add initial unidirectional roads from city i to city i+1
        for i in range(n - 1):
            adj_list[i].append(i + 1)
        
        def bfs():
            # Initialize the queue with the starting city (0) and distance (0)
            queue = deque([(0, 0)])
            # Set to keep track of visited cities
            visited = set([0])

            # Perform BFS
            while queue:
                # Get the current city and distance from the queue
                node, dist = queue.popleft()

                # If we reached the destination city (n-1), return the distance
                if node == n - 1:
                    return dist

                # Explore all neighbors of the current city
                for neighbor in adj_list[node]:
                    # If the neighbor has not been visited, add it to the queue
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append((neighbor, dist + 1))
            
            # If there's no path to the destination city, return infinity
            return float('inf')
        
        # List to store the results for each query
        res = []

        # Process each query
        for src, dst in queries:
            # Add the new road from src to dst
            adj_list[src].append(dst)
            # Find the shortest path from city 0 to city n-1 after adding the new road
            length = bfs()
            # Append the result to the list
            res.append(length)

        # Return the list of results
        return res