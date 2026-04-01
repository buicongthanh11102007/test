nums = list(map(int,input().split()))
target = int(input())
# dictionary có key là nums và value là index của nums
id_nums = {}  
for i in range (len(nums)):
    id_nums[nums[i]]=i
for i in range (len(nums)):
    if id_nums.get(target-nums[i]):
        print (f"{i} {id_nums[target-nums[i]]}")
        exit()