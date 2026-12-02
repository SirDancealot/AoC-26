order = "roygbvroygbv"
current_pos = "r"
number_of_each_waypoints: dict[str, int] = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
def distance_to(source: str, target: str):
    start_index = order.index(source)
    end_index = order.index(target, start_index+1)
    return end_index-start_index

total_dist = 0
with open("./02/input.txt") as file:
    for waypoint_target in file.read():
        if waypoint_target in number_of_each_waypoints:
            number_of_each_waypoints[waypoint_target] += 1
            total_dist += distance_to(current_pos, waypoint_target)
            current_pos = waypoint_target
print("Part 1: ", total_dist)

optimal_program = "r"*number_of_each_waypoints["r"]+"v"*number_of_each_waypoints["v"]+"b"*number_of_each_waypoints["b"]+"g"*number_of_each_waypoints["g"]+"y"*number_of_each_waypoints["y"]+"o"*number_of_each_waypoints["o"]
current_pos = "r"
total_dist = 0
for waypoint_target in optimal_program:
    total_dist += distance_to(current_pos, waypoint_target)
    current_pos = waypoint_target
print("Part 1: ", total_dist)