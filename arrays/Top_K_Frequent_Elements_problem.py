# class Top_k:
#     def top_k_freq(self,nums,k):
#         a={}
#         result=[]
#         for i in nums:
#             if i in a:
#                 a[i]+=1
#             else:
#                 a[i]=1
#         sorted_res=sorted(a.items(),key=lambda pair:pair[1],reverse=True)
#         for j in sorted_res[:k]:
#             result.append(j[0])
#         return result
# res=Top_k()
# print(res.top_k_freq([1,1,1,2,2,3],2))
# print(res.top_k_freq([1],1))
# print(res.top_k_freq([1,2,1,2,1,2,3,1,3,2],2))


## leetcode solution
# class Solution(object):
#     def topKFrequent(self, nums, k):
#         """
#         :type nums: List[int]
#         :type k: int
#         :rtype: List[int]
#         """
#         a={}
#         result=[]
#         for i in nums:
#             if i in a:
#                 a[i]+=1
#             else:
#                 a[i]=1
#         sorted_res=sorted(a.items(),key=lambda pair:pair[1],reverse=True)
#         for j in sorted_res[:k]:
#             result.append(j[0])
#         return result
