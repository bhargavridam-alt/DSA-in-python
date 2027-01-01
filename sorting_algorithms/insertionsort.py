nums = [3,2,9,4,5,1,4]
n = len(nums)
for i in range(1,n):
    key = nums[i]
    j = i-1
    while j>=0 and nums[j]>key:
        nums[j+1] = nums[j]
        j-=1
    nums[j+1] = key
print(nums) #[1, 2, 3, 4, 4, 5, 9]
# t.c = O(n(n+1)/2) , s.c = O(1).
