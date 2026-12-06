agent = (2, 2)
points = {(1, 1), (5, 5), (0, 3)}

closest_point = list(points)[0]
min_distance = abs(agent[0] - closest_point[0]) + abs(agent[1] - closest_point[1])

for point in points:
    distance = abs(agent[0] - point[0]) + abs(agent[1] - point[1])
    if distance < min_distance:
        min_distance = distance
        closest_point = point

print(closest_point)
