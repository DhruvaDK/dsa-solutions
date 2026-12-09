# nums = [100,4,200,1,3,2]
# nums_set=set(nums)
# longest=0
# for num in nums_set:
#     if num - 1 not in nums_set:
#         current_num=num
#         count=1
#         while current_num +1 in nums_set:
#             current_num +=1
#             count +=1
#         longest=max(longest,count)
# print(longest)

def longest_cons_num(nums):
    nums_set=set(nums)
    longest=0
    for num in nums_set:
        if num - 1 not in nums_set:
            current_num=num
            count=1
            while current_num +1 in nums_set:
                current_num +=1
                count +=1
            longest=max(longest,count)
    return longest
print(longest_cons_num([100,4,200,1,3,2]))