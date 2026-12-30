# prestoring values in data(sets,dict,list) for later use is simply known as hashing.
# n = [2,6,2,1,3,4,5,3,2,4,3,6,7,8,9,5,4,2]
# m = [10,111,1,9,5,67,2]
# constraint -> 1<=n[i]<=10,1<=n.length(),m.length()<=10**8
# we have to give the list of len(m) denoting no. of occurence of elements of m in n.

# brute force.
# for i in m:
    # count = 0
    # for j in n:
    #     if i==j:
    #         count+=1
    # print(count)
# t.c = O(m*n) , s.c = O(1)

# optimal.
# hashlist = [0]*11
# for i in n:
#     hashlist[i]+=1
# for j in m:
#     if 1<=j<=10:
#         print(hashlist[i])
#     else:
#         print(0)
# t.c = O(m+n) , s.c = O(11)

# dict method.
# x = {}
# for i in n:
#     x[i] = x.get(i,0)+1
# for j in m:
#     if j not in x:
#         print(0)
#     else:
#         print(x[j])
# easy method to write above code in simple manner.   
# for i in x:
#     print(x.get(i,0))

# character hashing.
s = "ewnlxsamwioqmovnwfasvf"
d = ["s","w","o","f"]
hashlist = [0]*26
for i in s:
    hashlist[ord(i)-97]+=1
for i in d:
    print(hashlist[ord(i)-97])
# t.c = O(m+n) , s.c = O(26)

