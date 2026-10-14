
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


## two pointer approch
s = "racecar"

left=0
right=len(s)-1
is_pal=True
while left < right:
    while left < right and not s[left].isalnum():
        left+=1
    while left<right and not s[right].isalnum():
        right-=1
    if s[left].lower() != s[right].lower():
        is_pal = False
        break
    left+=1
    right-=1
if is_pal:
    print("palindrome")
else:
    print("not palindrome")

