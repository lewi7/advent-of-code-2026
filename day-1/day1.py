import heapq
from collections import Counter

with open("./day-1/input.txt") as f:
    nums = [int(line) for line in f.read().split()]

freq = Counter(nums)

most = heapq.nlargest(3,freq.items(), key= lambda kv: kv[1])
least = heapq.nsmallest(3,freq.items(), key= lambda kv: kv[1])


ansMost = 1
ansLeast = 1
for num in most:
    ansMost = ansMost * num[0]

for num in least:
    ansLeast = ansLeast * num[0]


print(ansMost)
print(ansLeast)

