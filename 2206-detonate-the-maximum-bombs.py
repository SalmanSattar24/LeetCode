# # 2206 - Detonate the Maximum Bombs
#
# Difficulty: Medium
#
# You are given a list of bombs. The range of a bomb is defined as the area where
# its effect can be felt. This area is in the shape of a circle with the center as
# the location of the bomb.
#
# The bombs are represented by a 0-indexed 2D integer array bombs where bombs[i] =
# [xi, yi, ri]. xi and yi denote the X-coordinate and Y-coordinate of the location
# of the ith bomb, whereas ri denotes the radius of its range.
#
# You may choose to detonate a single bomb. When a bomb is detonated, it will
# detonate all bombs that lie in its range. These bombs will further detonate the
# bombs that lie in their ranges.
#
# Given the list of bombs, return the maximum number of bombs that can be
# detonated if you are allowed to detonate only one bomb.
#
#
# Example 1:
#
#
# Input: bombs = [[2,1,3],[6,1,4]] Output: 2 Explanation: The above figure shows
# the positions and ranges of the 2 bombs. If we detonate the left bomb, the right
# bomb will not be affected. But if we detonate the right bomb, both bombs will be
# detonated. So the maximum bombs that can be detonated is max(1, 2) = 2.
#
#
# Example 2:
#
#
# Input: bombs = [[1,1,5],[10,10,5]] Output: 1 Explanation: Detonating either bomb
# will not detonate the other bomb, so the maximum number of bombs that can be
# detonated is 1.
#
#
# Example 3:
#
#
# Input: bombs = [[1,2,3],[2,3,1],[3,4,2],[4,5,3],[5,6,4]] Output: 5 Explanation:
# The best bomb to detonate is bomb 0 because:
# - Bomb 0 detonates bombs 1 and 2. The red circle denotes the range of bomb 0.
# - Bomb 2 detonates bomb 3. The blue circle denotes the range of bomb 2.
# - Bomb 3 detonates bomb 4. The green circle denotes the range of bomb 3.
# Thus all 5 bombs are detonated.
#
#
#
# Constraints:
#
#
# 1 <= bombs.length <= 100 bombs[i].length == 3 1 <= xi, yi, ri <= 105
#

class Solution:
    def maximumDetonation(self, bombs: List[List[int]]) -> int:
        
        # create the adjacency list
        adj_list = collections.defaultdict(list) 
        # Example: {0 : [1, 3], 1 : [2, 3, 4], 2 : [], 3 : [1, 4], 4 : [3, 0]}
        
        for i in range(len(bombs)):
            for j in range(i + 1, len(bombs)):

                x1, y1, r1 = bombs[i]
                x2, y2, r2 = bombs[j]

                # calculate distance
                dist = sqrt((x2 - x1)**2 + (y2 - y1)**2)

                # add b2 to list of b1 if r2 >= d
                if r1 >= dist:
                    adj_list[i].append(j)
                
                # add b1 to list of b2 if r1 >= d
                if r2 >= dist:
                    adj_list[j].append(i)
                
        
        # dfs solution
        def dfs(i, visited):
            
            if i in visited:
                return 0
            
            visited.add(i)

            for nei in adj_list[i]:
                dfs(nei, visited)
            
            return len(visited)
        
        
        # bfs solution
        def bfs(bomb, visited):
            
            queue = deque()
            queue.append(bomb)
            visited.add(bomb)

            while queue:

                for _ in range(len(queue)):
                    
                    cur = queue.popleft()

                    # check all neighbors
                    for nei in adj_list[cur]:

                        # if this bomb is already detonated
                        if nei in visited:
                            continue
                        
                        # otherwise, add it to visited and queue
                        visited.add(nei)
                        queue.append(nei)
                
            return len(visited)

    

        res = 0

        for b in range(len(bombs)):
            
            # dfs
            # res = max(res, dfs(b, set()))

            # bfs
            res = max(res, bfs(b, set()))

        return res