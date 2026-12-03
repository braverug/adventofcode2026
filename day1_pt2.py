def emptyLine():
    try:
        return int(input())
    except (EOFError, ValueError):
        return "error"

array = []
unique = []

while True:
    number = emptyLine()
    if number == "error":
        break
    array.append(number)

values = {}

for i in range(len(array)):
    if array[i] not in values:
        values[array[i]] = 1
        unique.append(array[i])
    else:
        values[array[i]] += 1

one, two, three = float('inf'), float('inf'), float('inf')
id1, id2, id3 = 0, 0, 0

for i in unique:
    if values[i] < one:
        three = two
        two = one
        one = values[i]

        id3 = id2
        id2 = id1
        id1 = i
    elif values[i] < two:
        three = two
        two = values[i]

        id3 = id2
        id2 = i
    elif values[i] < three:
        three = values[i]

        id3 = i

answer = id1 * id2 * id3
print(answer)
