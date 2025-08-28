# # 3763 - Separate Squares I
#
# Difficulty: Medium
#
# You are given a 2D integer array squares. Each squares[i] = [xi, yi, li]
# represents the coordinates of the bottom-left point and the side length of a
# square parallel to the x-axis.
#
# Find the minimum y-coordinate value of a horizontal line such that the total
# area of the squares above the line equals the total area of the squares below
# the line.
#
# Answers within 10-5 of the actual answer will be accepted.
#
# Note: Squares may overlap. Overlapping areas should be counted multiple times.
#
#
# Example 1:
#
#
# Input: squares = [[0,0,1],[2,2,1]]
#
# Output: 1.00000
#
# Explanation:
#
#
#
# Any horizontal line between y = 1 and y = 2 will have 1 square unit above it and
# 1 square unit below it. The lowest option is 1.
#
#
# Example 2:
#
#
# Input: squares = [[0,0,2],[1,1,1]]
#
# Output: 1.16667
#
# Explanation:
#
#
#
# The areas are:
#
#
# Below the line: 7/6 * 2 (Red) + 1/6 (Blue) = 15/6 = 2.5. Above the line: 5/6 * 2
# (Red) + 5/6 (Blue) = 15/6 = 2.5.
#
#
# Since the areas above and below the line are equal, the output is 7/6 = 1.16667.
#
#
#
# Constraints:
#
#
# 1 <= squares.length <= 5 * 104 squares[i] = [xi, yi, li] squares[i].length == 3
# 0 <= xi, yi <= 109 1 <= li <= 109 The total area of all the squares will not
# exceed 1012.
#

class Solution:
    def separateSquares(self, squares: List[List[int]]) -> float:
        """
        Finds a horizontal line that separates the given squares into two groups 
        such that the difference in their areas is minimized.
        
        Args:
            squares: List of squares where each square is represented as [x, y, l]
                     (x, y) is the bottom-left corner coordinate, 
                     l is the side length.
        
        Returns:
            float: The y-coordinate of the optimal dividing line.
        """
        
        def calculateArea(line):
            """
            Calculates the area difference between squares above 
            and below the given line.
            
            Args:
                line: y-coordinate of the horizontal line to evaluate.
            
            Returns:
                float: Difference between upper area (above line) 
                       and lower area (below line).
            """
            upper_area = 0
            lower_area = 0

            for x, y, l in squares:
                # Square is entirely above the line
                if line <= y:
                    upper_area += l*l
                
                # Square is entirely below the line
                elif line >= y + l:
                    lower_area += l*l
                
                # Square is intersected by the line
                else:
                    upper_area += ((y + l) - line) * l  # Area above the line
                    lower_area += (line - y) * l        # Area below the line
            
            return upper_area - lower_area

        # Find the overall bounds of all squares (lowest bottom and highest top)
        y_hi, y_lo = float('-inf'), float('inf')
        for _, y, l in squares:
            y_hi = max(y_hi, y + l)  # Track highest top edge
            y_lo = min(y_lo, y)      # Track lowest bottom edge

        # Initialize binary search bounds
        hi, lo = float(y_hi), float(y_lo)
        max_iterations = 50        # Maximum iterations to prevent infinite loops
        tolerance = 1e-5          # Acceptable difference between areas
        best_mid = float('inf')    # Track the best line found so far

        # Binary search to find the optimal dividing line
        for _ in range(max_iterations):
            mid = (lo + hi) / 2.0  # Candidate line
            
            net_diff = calculateArea(mid)  # Calculate area difference

            # If difference is within tolerance, we found a good candidate
            if net_diff <= tolerance:
                best_mid = min(best_mid, mid)  # Track the lowest valid line
                hi = mid  # Search lower half for potentially better solution
            
            # If upper area is larger, need to move line up
            elif net_diff > tolerance:
                lo = mid
            
            # If lower area is larger (net_diff negative), move line down
            # This 'else' is kinda unnecessary because this case is taken 
            # care of in the first if-statement
            else:
                hi = mid

        # Return the best line found (or infinity if none found, though unlikely)
        return best_mid