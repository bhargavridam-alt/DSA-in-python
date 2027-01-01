nums = [3,2,9,4,5,1,4]
def selection_sort(nums):
    n = len(nums)
    for i in range(n):
        min_index=i
        for j in range(i+1,n):
            if nums[j]<nums[min_index]:
                min_index = j
        nums[min_index],nums[i] = nums[i],nums[min_index]
selection_sort(nums)
print(nums) # output = [1, 2, 3, 4, 4, 5, 9]
# t.c = O(n(n+1)/2) , s.c = O(1)



