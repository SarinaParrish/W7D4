w = int(input())

# A watermelon can be split into two even parts only if:
# 1. The weight is even, AND
# 2. It is greater than 2
if w % 2 == 0 and w > 2:
    print("YES")
else:
    print("NO")