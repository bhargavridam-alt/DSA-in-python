# keepiung track of no of occurences of a character according to question.
# store freq in dict.
# method 1.
nums = [5,6,7,7,1,9,111,1,1,5,1,1]
map = {}
x = 1
for i in range(len(nums)):
    if nums[i] in map:
        map[nums[i]] +=1
    else:
        map[nums[i]] = 1
print(map[x])
# t.c = O(N) and s.c = O(N)

# method 2
nums = [5,6,7,7,1,9,111,1,1,5,1,1]
map = {}
x = 1
for i in range(len(nums)):
    map[nums[i]] = map.get(nums[i],0)+1
print(map[x])