from collections import defaultdict

input = ""
with open('input.txt') as f:
    input = f.read()


positions = {
    "r": {"o":1, "y":2, "g":3, "b":4, "v":5, 'r':6},
    'o': {'y':1, 'g':2, 'b':3, 'v':4, 'r':5, 'o':6},
    'y': {'g':1, 'b':2, 'v':3, 'r':4, 'o':5, 'y':6},
    'g': {'b':1, 'v':2, 'r':3, 'o':4, 'y':5, 'g':6},
    'b': {'v':1, 'r':2, 'o':3, 'y':4, 'g':5, 'b':6},
    'v': {'r':1, 'o':2, 'y':3, 'g':4, 'b':5, 'v':6},
}


# part 1

result = 0
curr = 'r'
for way in input.strip():
    result += positions[curr][way]
    curr = way

print(result)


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
        if positions[curr][l] > farthest[1]:
            farthest = (l, positions[curr][l])
    str_builder += farthest[0] * count[farthest[0]]
    curr = farthest[0]
    remaining_letters.remove(farthest[0])

print(str_builder)

