## just my code like i am trying it first
# class is_anagram:
#     def is_anagram(self,s,t):
#         if len(s)!=len(t):
#             return False
#         if sorted(s)==sorted(t):
#             return True
#         else:
#             return False
# a1=is_anagram()
# print(a1.is_anagram("anagram","naagram"))
# print(a1.is_anagram("anagram","naagra"))


## leetcode problem solution ## sorting approch

# class Solution(object):
#     def isAnagram(self, s, t):
#         """
#         :type s: str
#         :type t: str
#         :rtype: bool
#         """
#         if len(s)!=len(t):
#             return False
#         if sorted(s)==sorted(t):
#             return True
#         else: 
#             return False
# 

### using counting approch with dictionary

# class Counting:
#     def anagram(s,t):
#         count_1={}
#         for letter in s:
#             if letter in count_1:
#                 count_1[letter]+=1
#             else:
#                 count_1[letter]=1
#         count_2={}
#         for letter in t:
#             if letter in count_2:
#                 count_2[letter]+=1
#             else:
#                 count_2[letter]=1   
#         return count_1==count_2

# print(Counting.anagram("anagram","nagaram"))
# print(Counting.anagram("rat","car"))



def to_check_vowels(filename):
    count=0
    vowels="aeiou"
    for i in filename:
        if i in vowels:
            count+=1
    return count
print(to_check_vowels("Automation"))