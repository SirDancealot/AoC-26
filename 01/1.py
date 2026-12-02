occurences: dict[int,int] = {}

with open("./01/input.txt") as file:
    for line in file.readlines():
        number = int(line)
        val = occurences.get(number, 0)
        occurences[number] = val + 1

occurence_list = [(key, val) for (key, val) in occurences.items()]
occurence_list.sort(key=lambda item: item[1], reverse=True)
print("Part 1 solution: ", occurence_list[0][0]*occurence_list[1][0]*occurence_list[2][0])
print("Part 2 solution: ", occurence_list[-1][0]*occurence_list[-2][0]*occurence_list[-3][0])