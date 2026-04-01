# 1 2 3 4
# 3

nums = list(map(int, input().split()))
target = int(input())
for i in range(len(nums)):
    for j in range(len(nums)):
        if i!=j and nums[i]+nums[j]==target:
            print(f"{i} {j}")
            exit()
