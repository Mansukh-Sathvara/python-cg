
# for row in range(3):
#     for column in range(1,6):
#         print("*",end="")
#     print("")    
    
# for i in range(4,0,-1):
#     for j in range(i):
#         print("*",end="")
#     print()        

# for i in range(1,6):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()    

    #########################
# n=int(input("Enter a Number:-"))
# for i in range(1,n+1,):
#     for j in range(1,i+1):
#         print("*",end="")
#     print()    

#     n=int(input("Enter a Number:-"))
#     for i in range(n+1,1,-1):
#         for j in range(1,i+1):
#             print("*",end="")
#         print()    

 #########################
#     *
#    **
#   ***
#  ****
# *****

# n=int(input("Enter a Number:-"))
# for i in range(1,n):
#     for j in range(1, n-i):
#         print(" ",end="")
#     for k in range(1, i+1):
#         print("*",end="")
#     print()        
        
        #########################
# for i in range(5,1):
#     for j in range(1, i+1):
#         print(" ",end="")
#     for k in range(1,i-1):
#         print("*",end="")
#     print()         



 #########################
# piramid stachur
for i in range(1,6):
    for j in range(1,6-i):
        print(" ", end="")
    for k in range(2*i-1):
        print("*",end="")
    print()        