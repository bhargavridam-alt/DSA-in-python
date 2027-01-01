# adjacent swaps.
nums = [3,2,9,4,5,1,4]
n = len(nums)
for i in range(n-2,-1,-1):
    for j in range(0,i+1):
        if nums[j]>nums[j+1]:
            nums[j+1],nums[j] = nums[j],nums[j+1]
print(nums) #output = [1, 2, 3, 4, 4, 5, 9]
# t.c = O(n**2) , s.c = O(1).