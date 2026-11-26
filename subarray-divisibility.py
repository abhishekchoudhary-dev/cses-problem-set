from collections import defaultdict
import random 
n = int(input())
nums = [int(d) for d in input().split()]

d = defaultdict(int)

rand = random.getrandbits(64)
d[0^rand]=1
prefix = [0] * (len(nums)+1)
curr = 0
cnt = 0
for num in nums:
    curr+=num
    cnt+= d[(curr%n)^rand]
    d[(curr%n)^rand]+=1
print(cnt)
