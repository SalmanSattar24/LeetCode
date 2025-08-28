# # 207 - Course Schedule
#
# Difficulty: Medium
#
# There are a total of numCourses courses you have to take, labeled from 0 to
# numCourses - 1. You are given an array prerequisites where prerequisites[i] =
# [ai, bi] indicates that you must take course bi first if you want to take course
# ai.
#
#
# For example, the pair [0, 1], indicates that to take course 0 you have to first
# take course 1.
#
#
# Return true if you can finish all courses. Otherwise, return false.
#
#
# Example 1:
#
#
# Input: numCourses = 2, prerequisites = [[1,0]] Output: true Explanation: There
# are a total of 2 courses to take. To take course 1 you should have finished
# course 0. So it is possible.
#
#
# Example 2:
#
#
# Input: numCourses = 2, prerequisites = [[1,0],[0,1]] Output: false Explanation:
# There are a total of 2 courses to take. To take course 1 you should have
# finished course 0, and to take course 0 you should also have finished course 1.
# So it is impossible.
#
#
#
# Constraints:
#
#
# 1 <= numCourses <= 2000 0 <= prerequisites.length <= 5000
# prerequisites[i].length == 2 0 <= ai, bi < numCourses All the pairs
# prerequisites[i] are unique.
#

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # Initialize an adjacency list to represent prerequisites
        prereq_map = {i: [] for i in range(numCourses)}
        
        # Populate the adjacency list with each course's prerequisites
        for course, prereq in prerequisites:
            prereq_map[course].append(prereq)
        
        # A set to keep track of courses in the current DFS path
        visited_map = set()

        # Define a helper function for Depth-First Search (DFS)
        def dfs(course):
            # If the course is already in the current path, a cycle is detected
            if course in visited_map:
                return False
            
            # If the course has no prerequisites, it can be finished
            if prereq_map[course] == []:
                return True

            # Mark the course as visited in the current path
            visited_map.add(course)
            
            # Perform DFS on all prerequisites
            for pre in prereq_map[course]:
                if not dfs(pre):
                    return False
            
            # Clear prerequisites to mark the course as fully processed
            prereq_map[course] = []
            
            # Remove the course from the current path
            visited_map.remove(course)
            
            # If no cycles were detected, return True
            return True

        # Check each course for cycles using DFS
        for course in range(numCourses):
            if not dfs(course):
                return False
        
        # If no cycles are found, all courses can be finished
        return True
