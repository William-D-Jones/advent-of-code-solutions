import sys

def get_squares(Tree, allow_rotation = False):
    Sq = []
    for r0, c0 in Tree:
        if allow_rotation:
            Search = [(r, c) for (r, c) in Tree if r <= r0 and c > c0]
        else:
            Search = [(r, c) for (r, c) in Tree if r == r0 and c > c0]
        for r1, c1 in Search:
            dr = r1 - r0
            dc = c1 - c0
            if (r1 + dc, c1 - dr) in Tree and (r0 + dc, c0 - dr) in Tree:
                Sq.append( ((r0, c0), (r1, c1)) )
    return Sq

# parsing
X = [list(l.strip()) for l in open(sys.argv[1], 'r')]
nrow = len(X)
ncol = len(X[0])
assert all(len(row) == ncol for row in X)
Tree = set((r, c) for r in range(nrow) for c in range(ncol) if X[r][c] == '#')

# part 1
Sq1 = get_squares(Tree, allow_rotation = False)
ans1 = len(Sq1)
print(ans1)

# part 2
Sq2 = get_squares(Tree, allow_rotation = True)
ans2 = len(Sq2)
print(ans2)

