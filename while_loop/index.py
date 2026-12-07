# i="hello"
# a=0
# while True:
#     print(a)
#     a = a + i
#     break

# n=int(input("Enter a number:"))
# while True:
#     print("you enterd :",n)
#     num=int(input("enter a number:"))
#     print("end")
#     break
   

# a="MOM"

# while a :
# 	print(a)
# print("Loop end")	
	
# a=int(input("ENter number:"))
# i=0
# while a > 0:
#     i=i*10 + a % 10
#     a=a//10
   
# print(i)




# a=int(input("ENter number:"))
# copy=a
# i=0
# while a > 0:
#     i=i*10 + a % 10
#     a=a//10
   
# # print(i)
# if i == copy:
#     print("palidore")
# else:
#     print("Not")


# a=int(input("enter a number:"))

# i = 0
# while True:
#     n=int(input("Enter number:"))
#     i=i+1
#     if a == n:
#         print(f"true:{i}")
#         break
#     else:
#         print("not")    
# print("end")




# # q1
# a="hello"
# while True:
#     print(a*5)
#     break

# i=1
# while i<=5:
#     print(f"HELLO:{i}")
#     i += 1

# # q2
# i=0
# while i<=9:
#     print(i)
#     i += 1

# #q3
# i=0
# while i<=10:
#     print(i)
#     i += 1

# #q4
# i=10
# while i>=1:
#     print(i)
#     i -= 1 

# #q5
# i=1
# while i<=50:
#     if i % 5 == 0:
#         print(i)
#     i += 1
 
# #q6
# i=1
# while i<=20:
#     if i % 2 == 0:
#         print(i)
#     i += 1         

# #q7
# i=1
# while i<19:
#     if i%2 == 1:
#         print(i)
#     i += 1    

# #q8
# i=1
# while i<19:
#     if i%3 ==0:
#         print(i)
#     i += 1    

# #q9
# i=20
# while i>=2:
#     if i%2==0:
#         print(i)
#     i -= 1    

# #q10
# n=int(input("Enter number:-"))

# while n:
#     if n>0:
#         print("positive")
#         break
#     else:
#         print("negative")  
#         break  
    
# #q11
# n = int(input("Enter Number:-"))
# i=0
# while i<=n:
#     if i%2==0:
#         print(i)
#     i += 1

# #q12
# n=int(input("Enter Number:-"))
# i=0
# while i<=n:
#     if i%2==1:
#         print(i)
#     i += 1    

# #q13
# n=int(input("Enter ANumber:-"))
# i=1
# while i<=n:
#     if i%3==0:
#         print(f"Number is divisible by 3:{i}")
#     i += 1

# #q14
# n=int(input("Enter Number:"))
# i=1
# while i<=n:
#     if i%2==0 and i%3==0:
#         print(i)
#     i += 1

# #q15
# n=int(input("Enter Number:"))

# i=1
# count=0
# while i<=n:
#     if i%2==0:
#         print(f"Even Numbers:{i}")
#     count += 1
#     i += 1
# print(f"count:{count}")

# #q16
# n = int(input("Enter Number:"))
# i = 0
# while i <= n:
#     i += 1
#     print(i+i)
 
# #q17
# n = int(input("Enter n: "))

# i = 1
# total = 0

# while i <= n:
#     if i % 2 == 0:
#         total = total + i

#     i = i + 1

# print("Sum of even numbers:", total)


# #q18
# n = int(input("Enter a Number:"))

# sum=0
# i=1

# while i<=n:
#     if i%2!=0:
#         sum+=i
#     i += 1
# print("sum of odd number:",sum)        

# #q19
# n=int(input("Enter A number:"))
# i=1

# while i<=10:
#     print(n*i) 
#     i += 1

# #q20
# n = int(input("Enter a number: "))
# product = 1
# i = 1

# while i <= n:
#     product *= i 
#     i += 1        
# print("Result:", product)

# #q21
# text = input("Enter a string: ")
# i = 0

# while i < len(text):
#     print(text[5])
#     i += 1

# #q22
# text=str(input("Enter a  string:"))
# i=0
# while i<len(text):
#     print(text[i],end=" ")
#     i += 1

# #q23
# text=str(input("Enter a Number:"))
# count=1
# while count<=len(text):
#     print(count)
#     count += 1

# #q24
# text=str(input("ENter a number:"))
# i=0
# while i<=len(text):
#     i += 1
# print(text.count("a"))    

# #q25
# text = input("Enter a string: ")
# uppercase_count = 0
# i = 0

# while i < len(text):
#     if text[i].isupper(): 
#         uppercase_count += 1
#     i += 1  

# print("Number of uppercase letters:", uppercase_count)

# #q26
# i=1

# while i<=3:
#     j=1
#     while j<=4:
#         print("*",end="")
#         j += 1
#     print()
#     i += 1    

# #q27
# i=1
# while i<=4:
#     j=1
#     while j<=4:
#         print("*", end=" ")
#         j += 1
#     print()
#     i += 1    

# #q28
# i=1
# while i<=5:
#     j=1
#     while j<=1*i:
#         print("*", end=" ")
#         j += 1
#     print()
#     i += 1    

# #q29
# i=1

# while i<=5:
#     j=1
#     while j<=1*i:
#         print(j, end=" ")
#         j += 1
#     print()
#     i += 1    

# #q30
# i=1
# while i<=5:
#     j=1
#     while j<=10:
#         print(i*j, end=" ")
#         j += 1
#     print()
#     i += 1    


# # # Extra qustion # #


# a = "mom"
# flag = True
# i = 0
# j = len(a) - 1

# while i < j:
#     if a[i] == a[j]:
#         i += 1
#         j -= 1
#     else:
#         flag = False
#         break
# if flag:
#     print("Palindrome.")
# else:
#     print("Not palindrome.")

# #extra
# a=int(input("Enter number:"))

# while a > 0:
#     n=a%10
#     print(n)
#     a=a//10 


# #extra
# n=int(input("Enter number:-"))
# total=0
# while n>0:
#     num=n%10
#     total += num
#     n=n // 10

# print("sum:",total)




# #extra
# n=int(input("Enter Number:-"))
# i=0
# while n > 0:
#     num=n % 10
#     i = i * 10 + num
#     n = n // 10
# print("Reverse:",i)    














# # match

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# op = input("Enter operator: ")

# match op:
#     case "*":
#         print("Multiplication:", a * b)
#     case "/":
#         print("Division:", a / b)
#     case "%":
#         print("Modulus:", a % b)
#     case "//":
#         print("Floor division:", a // b)
#     case _:
#         print("Invalid operator")
        
        
# a=int(input("Enter First Number"))
# b=int(input("Enter second Nunmber:"))

# op=1
# while op!=0:   #op ni jagyaye True.
#     op=input("Enter Opareters:[*,/,//,%]")

#     match op:
#         case "*":
#             print("Multiplication",a*b)
#         case "/":
#             print("Division",a/b)
#         case "//":
#             print("Flor Division",a//b)
#         case "%":
#             print("Modulas",a%b)
#         case _:
#             print("invalid oparetar")

# account = "Teacher"
# condition = 2

# match account:
#     case "student":
#         match condition:
#             case 1:
#                 print("view courses")
#             case 2:
#                 print("view results")
#     case "Teacher":
#         match condition:
#             case 1:
#                 print("view students")
#             case 2:
#                 print("view attendance")
#     case _:
#         print("Invalid account")


## practice ##
str=input("Enter string:").strip().lower()
flag=True
count=0

for i in range(0,len(str)-1):
    count += 1
    if str[i] == "o" :
        flag = False
        print("Found")
        break
if flag:
    print("Not Found")

