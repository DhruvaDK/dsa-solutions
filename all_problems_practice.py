## contains duplicate:

# def conatians_dup(nums):
#     seen= set()
#     for num in nums:
#         if num in seen:
#             return True
    
#         seen.add(num)
#     return False
# print(conatians_dup([1,2,3,4]))
# print(conatians_dup([1,2,3,1]))

### count the number of vowels in strings range

# def count_vowels(words,left,right):
#     count=0
#     vowels="aeiou"
#     for i in range(left,right+1):
#         if words [i][0] in vowels and words[i][-1] in vowels:
#             count+=1
#     return count
# print(count_vowels(words = ["are","amy","u"], left = 0, right = 2)) 

### two sum

# def two_sum(nums,target):
#     seen={}
#     for i, num in enumerate(nums):
#         compliment=target-num
#         if compliment in seen:
#             return [seen[compliment],i]
#         seen[num]=i
# print(two_sum([2,7,11,15],9))


## valid anagram 
# def valid_anagram(s,t):
#     count_1={}
#     for letter in s:
#         if letter in count_1:
#             count_1[letter]+=1
#         else:
#             count_1[letter]=1
#     count_2={}
#     for letter in t:
#         if letter in count_2:
#             count_2[letter]+=1
#         else:
#             count_2[letter]=1
#     return count_1 == count_2
# print(valid_anagram("anagram","nagara"))

## group anagram

# def group_anagram(str):
#     group={}
#     for i in str:
#         key=tuple(sorted(i))
#         if key in group:
#             group[key].append(i)
#         else:
#             group[key]=[i]
#     return list(group.values())
# print(group_anagram(["eat","tea","tan","ate","nat","bat"]))


### top k frequent elements

# def top_k_freq(nums,k):
#     group={}
#     res=[]
#     for i in nums:
#         if i in group:
#             group[i]+=1
#         else:
#             group[i]=1
#     sorted_res=sorted(group.items(),key=lambda pair:pair[1],reverse=True)

#     for j in sorted_res[:k]:
#         res.append(j[0])
#     return res
# print(top_k_freq([1,2,2,3,3,3,3,3],2))

## Product of array except self

# def product_array(nums):
#     n=len(nums)
#     left=[1]*n
#     for i in range(1,n):
#         left[i]=left[i-1]*nums[i-1]
#     right=[1]*n
#     for i in range(n-2,-1,-1):
#         right[i]=right[i+1]*nums[i+1]
#     answer=[1]*n
#     for i in range(0,n):
#         answer[i]=left[i]*right[i]
#     return answer
# print(product_array([1,2,3,4]))

## valid palindrome

# s="racecar"
# res=""
# for ch in s:
#     if ch.isalnum():
#         res=res+ch
# rev=""
# for ch in res:
#     rev=ch+rev
# a=rev.lower()
# if a==s:
#     print("palindrome")
# else:
#     print("not palindrome")

## valid palindrome using two pointer approch
# def valid_palindrome(s):
#     left=0
#     right=len(s)-1
#     while left < right:
#         if not s[left].isalnum():
#             left+=1
#         elif not s[right].isalnum():
#             right-=1
#         elif s[left].lower() != s[right].lower():
#             return False
#         else:
#             left+=1
#             right-=1
#     return True
# print(valid_palindrome("racecar"))
# print(valid_palindrome("raceca"))