# def product_of_array(num):
#     n=len(num)
#     left=[1]*n
#     for i in range(1,n):
#         left[i]=left[i-1]*num[i-1]
#     right=[1]*n
#     for i in range(n-2,-1,-1):
#         right[i]=right[i+1]*num[i+1]
#     answer=[1]*n
#     for i in range(0,n):
#         answer[i]=left[i]*right[i]
#     return answer
# print(product_of_array([1,2,3,4]))