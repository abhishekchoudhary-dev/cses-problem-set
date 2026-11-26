from collections import defaultdict
import random

n, target = map(int,input().split())
nums = [int(x) for x in input().split()]

d = defaultdict(int)
random = random.getrandbits(64)
d[0^random]=1 #main part of the algo
curr = 0
res = 0
for num in nums:
    curr+=num
    res+=d[(curr-target)^random]
    d[curr^random]+=1


print(res)