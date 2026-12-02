from collections import defaultdict

f = open('input.txt', 'r')


# dict
countIDs = defaultdict(int)

for line in f:
    id = line.strip()
    countIDs[id]+=1

toSort = []
for key, val in countIDs.items():
    toSort.append((key, val))


# Part 1

mostCommon = sorted(toSort, key = lambda x : x[1], reverse=True)

result1 = 1
for tup in mostCommon[:3]:
    result1 *= int(tup[0])

print(result1)


leastCommon = sorted(toSort, key = lambda x : x[1])

result2 = 1
for tup in leastCommon[:3]:
    result2 *= int(tup[0])

print(result2)


f.close()