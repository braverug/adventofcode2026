instruction = input()

array = []

for i in range(len(instruction)):
    array.append(instruction[i])

colors = {}
for i in range(len(array)):
    if array[i] not in colors:
        colors[array[i]] = 1
    else:
        colors[array[i]] += 1

letters = "rvbgyo"

newArray = []
for i in letters:
    if i in colors:
        for j in range(colors[i]):
            newArray.append(i)

waypoint = "roygbvroygbv"

prevIndex = 0
totalDistance = 0

for i in newArray:
    for j, char in enumerate(waypoint[prevIndex+1:12]):
        if i == char:
            distance = j + 1
            totalDistance += distance
            for k, check in enumerate(waypoint):
                if check == i:
                    prevIndex = k
                    break
            break

print(totalDistance)
