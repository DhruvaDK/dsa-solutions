def two_sum_index1(num,target):
    left=0
    right=len(num)-1
    while left < right:
        total=num[left]+num[right]
        if total==target:
            return [left+1,right+1]
        elif total < target:
            left+=1
        else:
            right-=1
                   
print(two_sum_index1([2,7,11,15],9))
