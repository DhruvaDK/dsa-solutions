
# s = "A man, a plan, a canal: Panama"
# a=s.lower()
# res=""
# for ch in a:
#     if ch.isalnum():
#         res=res+ch
# rev=""
# for ch in res:
#     rev=ch+rev
    
# if res == rev:
#     print("palindrome")
# else:
#     print("not")





# s = "racecar"
# res=""
# for ch in s:
#     if ch.isalnum():
#         res=res+ch
# a=res.lower()
# b=a[::-1]
# if a==b:

#     print("palindrome")
# else:
#     print("not palindrome")


## two pointer approch

# def check_valid_palindrome(s):
#     left=0
#     right=len(s)-1
#     while left < right:
#         if not s[left].isalnum():
#             left +=1
#         elif not s[right].isalnum():
#             right -=1
#         elif s[left].lower()!=s[right].lower():
#             return False
#         else:
#             left +=1
#             right -=1
#     return True
# print(check_valid_palindrome("A man, a plan, a canal: Panama"))


