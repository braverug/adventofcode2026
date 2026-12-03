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

unique.sort(reverse = True)

answer = unique[0] * unique[1] * unique[2]
print(answer)
