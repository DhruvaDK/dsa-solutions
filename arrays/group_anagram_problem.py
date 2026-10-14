# strs = ["eat","tea","tan","ate","nat","bat"]
# count={}
# for i in strs:
#     if i in count:
#         count[i]+=1
#     else:
#         count[i]=1
# print(count)
# res={}
# res=sorted(strs)
# print(res)
# res=sorted("eat")
# print(res)


# d = {}
# d[['a', 'e', 't']] = "hello"



### using my approch used method

# class group:
#     def group_anagram(self,strs):
#         group={}
#         for i in strs:
#             key=tuple(sorted(i))
#             if key in group:
#                 group[key].append(i)
#             else:
#                 group[key]=[i]
#         return list(group.values())
# res=group()
# print(res.group_anagram(["eat","tea","tan","ate","nat","bat"]))


### leetcode soultion

# class Solution(object):
#     def groupAnagrams(self, strs):
#         """
#         :type strs: List[str]
#         :rtype: List[List[str]]
#         """
#         group={}
#         for i in strs:
#             key=tuple(sorted(i))
#             if key in group :
#                 group[key].append(i)
#             else:
#                 group[key]=[i]
#         return list(group.values())

# d = {"cat": 3, "dog": 5}
# d["cat"] += 1 
# print(d["cat"])

# def group_anagram(str):
#     group={}
#     for i in str:
#         key=tuple(sorted(i))
#         if key in group:
#             group[key].append(i)
#         else:
#             group[key]=[i]
#     return list(group.values())
# print(group_anagram(str = ["eat", "tea", "tan", "ate", "nat", "bat"]))