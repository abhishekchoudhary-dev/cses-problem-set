n,q = map(int,input().split())
nums = [int(x) for x in input().split()]


prefix = [0] * (len(nums)+1)
curr = 0
for i,num in enumerate(nums):
    curr+=num
    prefix[i+1] = curr

for _ in range(q):
    start,end = map(int,input().split())
    print(prefix[end]-prefix[start-1])