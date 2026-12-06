import sys
import math
from collections import Counter

# parsing
X = [int(l.strip()) for l in open(sys.argv[1], 'r')]

# part 1
Num = Counter(X)
Sort = sorted([(count, num) for num, count in Num.items()], reverse = True)
n1 = 3
assert Sort[n1][0] < Sort[n1 - 1][0]
ans1 = math.prod(Sort[i][1] for i in range(n1))
print(ans1)

# part 2
n2 = 3
assert Sort[-(n2+1)][0] > Sort[-n2][0]
ans2 = math.prod(Sort[-(i+1)][1] for i in range(n2))
print(ans2)

