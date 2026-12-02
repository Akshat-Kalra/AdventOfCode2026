from collections import defaultdict

input = ""
with open('input.txt') as f:
    input = f.read()


positions = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}


# we can just use modulo arithmetic to get distance
def get_distance(a, b):
    dist = (positions[b] - positions[a]) % 6 
    if dist == 0:
        return 6
    else:
        return dist

# part 1
def part1(x):
    result = 0
    curr = 'r'
    for way in x.strip():
        result += get_distance(curr, way)
        curr = way
    return result

print(part1(input))

# part 2
# deduplicate the letters we have
# then starting at r, find the farthest letter (the one with the highest val from r)
# then append n of those letters to the string builder
# then replace r with that letter and repeat

# would be nice to have a count of each letter in the input
count = defaultdict(int)
for char in input.strip():
    count[char] += 1


remaining_letters = set()
for key in count:
    remaining_letters.add(key)


str_builder = ""
curr = 'r'
while len(remaining_letters) != 0:
    farthest = ("", -1)
    for l in remaining_letters:
        if get_distance(curr, l) > farthest[1]:
            farthest = (l, get_distance(curr, l))
    str_builder += farthest[0] * count[farthest[0]]
    curr = farthest[0]
    remaining_letters.remove(farthest[0])

print(part1(str_builder))

