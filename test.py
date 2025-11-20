# str1 = "PYnative29@#8496"
# res = 0
# ans = 0
# c=0
# for digit in str1:
    
#     if digit.isdigit():
#         res = res+int(digit)
#         c+=1
#         ans = (res/c)
   
# print(res,ans)


# s = "ABCDCDC"
# r= "CDC"
# c=0
# for i in range(len(s)):
#     if s[i:i+3]==r:
#         c+=1
# print(c)        


n=5
for i in range(1,n+1):
    for j in range(1, n+1):
        print("*", end=" ")
    print()    

# # n=5
# for i in range(n-1,0,-1):
#     for j in range(1,i+1):
#         print("*", end=" ")
#     print()   


n = 5

# Increasing triangle
# for i in range(1, n + 1):
#     for j in range(1, i + 1):
#         print("*", end=" ")
#     print()

# # Decreasing triangle
# for i in range(n - 1, 0, -1):
#     for j in range(1, i + 1):
#         print("*", end=" ")
#     print()