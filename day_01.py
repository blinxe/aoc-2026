from collections import Counter

with open('input_01.txt') as f:
    ids = [int(ln) for ln in f]

c = Counter(ids)
ordered = sorted(c, key=c.get)

top = ordered[-3:]
print(top[0] * top[1] * top[2])

bottom = ordered[:3]
print(bottom[0] * bottom[1] * bottom[2])
