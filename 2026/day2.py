import sys
from collections import Counter

Col = 'roygbv'
C2I = {col: ix for ix, col in enumerate(Col)}
num_col = len(Col)

# parsing
X = open(sys.argv[1], 'r').read().strip()

# part 1
pnt = C2I['r']
ans1 = 0
for col in X:
    ix = C2I[col]
    if ix > pnt:
        dist = (ix - pnt)
    else:
        dist = (num_col - pnt) + ix
    ans1 += dist
    pnt = ix
print(ans1)

# part 2
Cnt = Counter(X)
pnt = C2I['r']
ans2 = 0
while any(cnt > 0 for cnt in Cnt.values()):
    ix = pnt
    col = Col[ix:ix+1]
    while Cnt[col] <= 0:
        ix = (ix - 1) % num_col
        col = Col[ix:ix+1]
    if ix > pnt:
        dist = (ix - pnt)
    else:
        dist = (num_col - pnt) + ix
    Cnt[col] -= 1
    if Cnt[col] > 0:
        dist += num_col * Cnt[col]
        Cnt[col] = 0
    ans2 += dist
    pnt = ix
print(ans2)

