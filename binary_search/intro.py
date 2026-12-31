# we all have used the oxford dictionary atleast once.
# let we searched for a word love.
# now how would we will look fo it.
# i think best way is to open the dictionary.
# now let say blind opening give us word "p".
# what we will do ignore all the pages after that and again open a new page from left side.
# now there's "j".
# ignore the left part and move towards the l.
# that's how binary search works.
# if the question is sorted then for searching binary search is optimal.
# e.g
nums = [2,4,6,7,9,15,17,19]
target  = 6
# return the index of target.
# low = 0
# the space between low and high is search space.
# high = n-1
# mid = (low+high)//2

# iterative solution.
# def binary_search(nums,target):
#     n = len(nums)
#     low = 0
#     high = n-1
#     while low<=high:
#         mid = (low+high)//2
#         if nums[mid]==target:
#             return mid
#         elif nums[mid]<target:
#             low = mid+1
#         else:
#             high = mid-1
#     return -1

# recursive solution.
def binary_search(nums,low,high):
    if low>high:
        return -1 # target doesn't exist.
    mid = (low+high)//2
    if target==nums[mid]:
        return mid
    elif nums[mid]<target:
        return binary_search(nums,mid+1,high)
    return binary_search(nums,low,mid-1)
print(binary_search(nums,0,len(nums)-1))
# t.c = O(log|base2|n). (where n is len of nums) , s.c = O(1)

