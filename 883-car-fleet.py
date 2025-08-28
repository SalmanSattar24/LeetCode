# # 883 - Car Fleet
#
# Difficulty: Medium
#
# There are n cars at given miles away from the starting mile 0, traveling to
# reach the mile target.
#
# You are given two integer arrays position and speed, both of length n, where
# position[i] is the starting mile of the ith car and speed[i] is the speed of the
# ith car in miles per hour.
#
# A car cannot pass another car, but it can catch up and then travel next to it at
# the speed of the slower car.
#
# A car fleet is a single car or a group of cars driving next to each other. The
# speed of the car fleet is the minimum speed of any car in the fleet.
#
# If a car catches up to a car fleet at the mile target, it will still be
# considered as part of the car fleet.
#
# Return the number of car fleets that will arrive at the destination.
#
#
# Example 1:
#
#
# Input: target = 12, position = [10,8,0,5,3], speed = [2,4,1,1,3]
#
# Output: 3
#
# Explanation:
#
#
# The cars starting at 10 (speed 2) and 8 (speed 4) become a fleet, meeting each
# other at 12. The fleet forms at target. The car starting at 0 (speed 1) does not
# catch up to any other car, so it is a fleet by itself. The cars starting at 5
# (speed 1) and 3 (speed 3) become a fleet, meeting each other at 6. The fleet
# moves at speed 1 until it reaches target.
#
#
#
# Example 2:
#
#
# Input: target = 10, position = [3], speed = [3]
#
# Output: 1
#
# Explanation: There is only one car, hence there is only one fleet.
#
# Example 3:
#
#
# Input: target = 100, position = [0,2,4], speed = [4,2,1]
#
# Output: 1
#
# Explanation:
#
#
# The cars starting at 0 (speed 4) and 2 (speed 2) become a fleet, meeting each
# other at 4. The car starting at 4 (speed 1) travels to 5. Then, the fleet at 4
# (speed 2) and the car at position 5 (speed 1) become one fleet, meeting each
# other at 6. The fleet moves at speed 1 until it reaches target.
#
#
#
#
# Constraints:
#
#
# n == position.length == speed.length 1 <= n <= 105 0 < target <= 106 0 <=
# position[i] < target All the values of position are unique. 0 < speed[i] <= 106
#

class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # Step 1: Combine the initial position and speed for each car.
        # 'cars_data' will store tuples, each containing (initial_position, initial_speed).
        # This pairing helps to keep each car's related information together for easier processing.
        cars_data = [(car_position, car_speed) for car_position, car_speed in zip(position, speed)]

        # Step 2: Sort the 'cars_data' list based on the cars' initial positions.
        # The sorting is done in descending order ('reverse=True') by position (x[0] in the lambda).
        # This sorting strategy is critical for the algorithm: it allows us to analyze cars
        # from the one closest to the destination backwards. This simplifies fleet detection
        # because a car can only merge with a fleet that is already ahead of it.
        cars_data.sort(key=lambda x: x[0], reverse=True)

        # Step 3: Initialize a stack and a counter for the number of fleets.
        # The 'fleet_times' stack will store the calculated arrival time at the 'target'
        # for the leading car of each distinct fleet.
        # The 'num_fleets' variable will explicitly count the total number of car fleets.
        fleet_times = []
        num_fleets = 0 # This variable will be used to count fleets according to your specific logic.

        # Step 4: Iterate through the sorted 'cars_data' to determine fleet formation.
        # 'car_pos' represents the current car's initial position.
        # 'car_speed' represents the current car's constant speed.
        for car_pos, car_speed in cars_data:
            # Calculate the time it takes for the current car to reach the 'target' destination.
            # Time is calculated as: (Distance to Target) / Speed.
            # The distance for the current car is: (target - car_pos).
            current_car_arrival_time = (target - car_pos) / car_speed

            # Step 5: Apply your precise logic for fleet formation and counting.
            # This 'if' condition checks if the 'fleet_times' stack is NOT empty AND
            # if the 'current_car_arrival_time' is less than or equal to the arrival time
            # of the fleet leader currently at the top of the stack (fleet_times[-1]).
            # If this condition is true, it indicates that the current car will reach the destination
            # at the same time as, or faster than, the fleet directly in front of it.
            # Since cars cannot pass, this car will catch up and join that existing fleet.
            if fleet_times and current_car_arrival_time <= fleet_times[-1]:
                # Action for merging: When the current car merges into an existing fleet,
                # no new distinct fleet is formed. Therefore, the stack is unchanged,
                # and 'num_fleets' is not incremented here.
                pass
            # Else (this block executes if the 'fleet_times' stack is empty,
            # OR if 'current_car_arrival_time' is strictly greater than the top of the stack):
            # This means either this car is the very first to form a fleet (stack is empty),
            # or it's slower than the fleet ahead of it. In both scenarios, it begins a new, distinct fleet.
            else:
                # Action for a new fleet:
                # 1. Increment 'num_fleets' because a new distinct fleet has been identified.
                num_fleets += 1
                # 2. Append the 'current_car_arrival_time' to the stack. This time now represents
                #    the arrival time of this newly formed fleet's leading car.
                fleet_times.append(current_car_arrival_time)

        # Step 6: Return the final count of car fleets.
        # Your code explicitly returns the value stored in the 'num_fleets' variable,
        # which was incremented each time a new fleet was determined to form.
        return num_fleets