with open('input_03.txt') as f:
    rows = [r.strip() for r in f]

# p1
squares = 0
for ri, row in enumerate(rows):
    for ci, c in enumerate(row):
        if c == '.':
            continue
        for i in range(1, len(row) - ci):
            if ri + i >= len(rows):
                break
            if (
                row[ci + i] == '#'
                and rows[ri + i][ci] == '#'
                and rows[ri + i][ci + i] == '#'
            ):
                squares += 1
print('p1:', squares)

# p2
trees = {
    (ri, ci) for ri, row in enumerate(rows) for ci, c in enumerate(row) if c == '#'
}
treelist = list(trees)
squares = set()
for i, tree in enumerate(treelist):
    for o1 in treelist[i + 1 :]:
        dr, dc = o1[0] - tree[0], o1[1] - tree[1]
        o2 = (tree[0] + dc, tree[1] - dr)
        o3 = (o1[0] + dc, o1[1] - dr)
        if o2 in trees and o3 in trees:
            sq = tuple(sorted([tree, o1, o2, o3]))
            squares.add(sq)
        # mirror
        o2 = (tree[0] - dc, tree[1] + dr)
        o3 = (o1[0] - dc, o1[1] + dr)
        if o2 in trees and o3 in trees:
            sq = tuple(sorted([tree, o1, o2, o3]))
            squares.add(sq)

print('p2:', len(squares))
