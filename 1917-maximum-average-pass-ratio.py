# # 1917 - Maximum Average Pass Ratio
#
# Difficulty: Medium
#
# There is a school that has classes of students and each class will be having a
# final exam. You are given a 2D integer array classes, where classes[i] = [passi,
# totali]. You know beforehand that in the ith class, there are totali total
# students, but only passi number of students will pass the exam.
#
# You are also given an integer extraStudents. There are another extraStudents
# brilliant students that are guaranteed to pass the exam of any class they are
# assigned to. You want to assign each of the extraStudents students to a class in
# a way that maximizes the average pass ratio across all the classes.
#
# The pass ratio of a class is equal to the number of students of the class that
# will pass the exam divided by the total number of students of the class. The
# average pass ratio is the sum of pass ratios of all the classes divided by the
# number of the classes.
#
# Return the maximum possible average pass ratio after assigning the extraStudents
# students. Answers within 10-5 of the actual answer will be accepted.
#
#
# Example 1:
#
#
# Input: classes = [[1,2],[3,5],[2,2]], extraStudents = 2 Output: 0.78333
# Explanation: You can assign the two extra students to the first class. The
# average pass ratio will be equal to (3/4 + 3/5 + 2/2) / 3 = 0.78333.
#
#
# Example 2:
#
#
# Input: classes = [[2,4],[3,9],[4,5],[2,10]], extraStudents = 4 Output: 0.53485
#
#
#
# Constraints:
#
#
# 1 <= classes.length <= 105 classes[i].length == 2 1 <= passi <= totali <= 105 1
# <= extraStudents <= 105
#

class Solution:
    def maxAverageRatio(self, classes: List[List[int]], extraStudents: int) -> float:
        # Initialize max heap to store (-gain, passes, total) tuples
        # Using negative gain for max heap since Python only has min heap
        max_heap = []

        def calculate_gain(passes, total):
            """
            Calculate the gain in ratio if we add one student
            Args:
                passes (int): Current number of passing students
                total (int): Current total students
            Returns:
                float: Difference between new and old passing ratios
            """
            old_ratio = passes / total
            new_ratio = (passes + 1) / (total + 1)
            return new_ratio - old_ratio
        
        # Calculate initial gains for each class and add to heap
        for passes, total in classes:
            gain_in_ratio = calculate_gain(passes, total)
            # Store negative gain for max heap behavior
            heappush(max_heap, (-gain_in_ratio, passes, total))
        
        # Distribute extra students to maximize overall ratio
        while extraStudents > 0:
            # Get class with highest potential gain
            _, passes, total = heappop(max_heap)
            
            # Add one student (both passing and total)
            passes += 1
            total += 1
            extraStudents -= 1

            # Calculate new gain with updated numbers
            new_ratio = calculate_gain(passes, total)
            
            # Push back to heap with updated values
            heappush(max_heap, (-new_ratio, passes, total))
        
        # Calculate final average passing ratio
        res = 0.0
        
        # Sum up all final passing ratios
        while max_heap:
            _, passes, total = heappop(max_heap)
            res += passes / total

        # Return average by dividing by number of classes
        return res / len(classes)