# # 2317 - Count Collisions on a Road
#
# Difficulty: Medium
#
# There are n cars on an infinitely long road. The cars are numbered from 0 to n -
# 1 from left to right and each car is present at a unique point.
#
# You are given a 0-indexed string directions of length n. directions[i] can be
# either 'L', 'R', or 'S' denoting whether the ith car is moving towards the left,
# towards the right, or staying at its current point respectively. Each moving car
# has the same speed.
#
# The number of collisions can be calculated as follows:
#
#
# When two cars moving in opposite directions collide with each other, the number
# of collisions increases by 2. When a moving car collides with a stationary car,
# the number of collisions increases by 1.
#
#
# After a collision, the cars involved can no longer move and will stay at the
# point where they collided. Other than that, cars cannot change their state or
# direction of motion.
#
# Return the total number of collisions that will happen on the road.
#
#
# Example 1:
#
#
# Input: directions = "RLRSLL" Output: 5 Explanation: The collisions that will
# happen on the road are:
# - Cars 0 and 1 will collide with each other. Since they are moving in opposite
#   directions, the number of collisions becomes 0 + 2 = 2.
# - Cars 2 and 3 will collide with each other. Since car 3 is stationary, the
#   number of collisions becomes 2 + 1 = 3.
# - Cars 3 and 4 will collide with each other. Since car 3 is stationary, the
#   number of collisions becomes 3 + 1 = 4.
# - Cars 4 and 5 will collide with each other. After car 4 collides with car 3, it
#   will stay at the point of collision and get hit by car 5. The number of
#   collisions becomes 4 + 1 = 5.
# Thus, the total number of collisions that will happen on the road is 5.
#
#
# Example 2:
#
#
# Input: directions = "LLRR" Output: 0 Explanation: No cars will collide with each
# other. Thus, the total number of collisions that will happen on the road is 0.
#
#
# Constraints:
#
#
# 1 <= directions.length <= 105 directions[i] is either 'L', 'R', or 'S'.
#

class Solution:
    def countCollisions(self, directions: str) -> int:
        collisions = 0
        stack = [] # The stack will store cars from left to right that haven't collided yet,
                   # or have become stationary ('S') due to a collision.

        for direction in directions:
            # Case 1: An 'L' car is encountered.
            # It can collide if there are cars on the stack.
            # It will collide with the car at the top of the stack if that car is 'R' or 'S'.
            # If it's 'L', no collision.
            if direction == 'L':
                if stack: # Check if there's anything on the stack to collide with
                    # If the car on top of the stack is 'R', it's an 'RL' collision.
                    # This adds 2 collisions, and both become 'S'.
                    if stack[-1] == 'R':
                        collisions += 2
                        stack.pop() # 'R' is now stationary, so remove it and replace with 'S'
                        stack.append('S') # Add the newly stationary car
                    # If the car on top of the stack is 'S', it's an 'SL' collision.
                    # This adds 1 collision, and the 'L' becomes 'S'.
                    elif stack[-1] == 'S':
                        collisions += 1
                        stack.append('S') # The 'L' becomes 'S', joining the existing 'S'
                    # If the top of the stack is 'L', no collision, simply add 'L' (though it won't stay)
                    # This is handled by the general append below if 'L' doesn't collide
                    # or if the previous R/S case changes 'direction' to 'S'
                # If stack is empty, an 'L' car just drives off to the left, no collision.
                else:
                    # An 'L' car cannot collide if the stack is empty (nothing to its right).
                    # We don't append it as it effectively leaves the road.
                    pass # Do nothing, it just drives off

            # Case 2: An 'R' or 'S' car is encountered.
            # 'R' cars are pushed onto the stack. They wait for 'L' or 'S' cars.
            # 'S' cars are also pushed onto the stack. They act as collision points.
            else: # direction == 'R' or direction == 'S'
                stack.append(direction)

            # --- Handle Chain Reactions ---
            # This is crucial for scenarios like "RRS" where the last 'R' hits an 'S',
            # then the first 'R' hits the newly stationary car.
            # This loop runs AFTER an initial collision (if any) or if a car
            # was initially an 'S' and is now hit by an 'R' from the left.
            # The loop continues as long as:
            # 1. There are at least two cars on the stack.
            # 2. The second-to-last car is an 'R' (moving right).
            # 3. The last car (top of stack) is an 'S' (stationary).
            # This signifies an 'R' hitting an 'S'.
            while len(stack) >= 2 and stack[-2] == 'R' and stack[-1] == 'S':
                collisions += 1 # Add 1 for this 'RS' collision
                stack.pop(-2)   # Remove the 'R' as it becomes 'S'. The 'S' remains.
                                # The effective result is that the 'R' becomes an 'S',
                                # but since the 'S' is already there, we just add the collision.

        # The initial problem description has a slightly ambiguous example 1 (RLRSLL -> 5).
        # A common simplification for this problem involves filtering out leading 'L's
        # and trailing 'R's because they can never collide. The solution above correctly
        # handles cars entering the 'stationary' state and propagating collisions.

        return collisions