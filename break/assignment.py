# # 1..
# for i in range(1, 8):
#     if i == 5:
#         break
#     print(i)
# print("Finished")
# # out:-
# 1
# 2
# 3
# 4
# "Finished"

# # 2..
# word = "skyline"

# for ch in word:
#     if ch in "aeiou":
#         break
#     print(ch)
# # out:-
# "s""k""y""l"

# # 3..
# n = 2

# while n <= 10:
#     print(n)
#     if n == 6:
#         break
#     n += 2
# # out:-     
# 2
# 4
# 6

# # 4..
# n=int(input("Enter Number:"))
# for i in range(1, n + 1):

#     if i == 7:
#         break
#     print(i, end=" ")

# # 5..
# n = str(input("Enter string:")).lower()
# target = input("Enter target character: ")
# for i in n:
#     print(i,end=" ")
#     if i == target:
#         break
  
# 6..
# while True:
#     num = int(input("Enter a Number: "))
#     if num < 0:
#         break
#     print(num, end=" ")

# # 7..
# for row in range(1, 4):
#     for col in range(1, 5):
#         if col == 3:
#             break
#         print(row, col)
# # out:-because outer loop is not connected a condition.
# 11
# 12
# 21
# 22
# 31
# 32

# # 8..
# n = input("Enter sentence:")
# target = input("Enter target:")

# if target in n:
#     print("Found")
# else:
#     print("Not Found")

# # 9..
# for i in range(1, 7):
#     if i == 4:
#         continue
#     print(i)
# # out:-
# 12356

# # 10..
# for ch in "education":
#     if ch in "aeiou":
#         continue
#     print(ch, end="")
# # out:-dctn

# # 11..
# n = 0

# while n < 5:
#     n += 1
#     if n == 3:
#         continue
#     print(n)
# # out:-
# 1245

# # 12..
# n=int(input("Enter a number:"))
# for i in range(1,n+1):
#     if i % 3 ==0:
#         continue
#     print(i)
#     i += 1

# # 13..
# stri = input("Enter String:")
# target = input("Enter letter:")

# for ch in stri:
#     if ch == target:
#         continue
#     print(ch, end="")

# # 14..
# num=(input("Enter marks:").split())
# for i in  num:
#     if int(i) < 40:
#         continue
#     print(i,end=" ")

# # 15..
# for i in range(1, 5):
#     if i == 2:
#         continue
#     print("A", i)
#     print("B", i)
# # out:-
# "A 1"
# "B 1"
# "A 3"
# "B 3"
# "A 4"
# "B 4"

# # 16..
# n = 0

# while n < 5:
#     n += 1
#     if n == 3:
#         continue
#     # n += 1
#     print(n)
    
# # 17..
# sentens = input("Enter a name:").lower()
# count = 0
# for letter in sentens:
#     if letter in "aeiou":
#         continue
#     count += 1
# print(count)

# # 18..
# for i in range(1, 4):
#     print(i)
# else:
#     print("Done")
# # out:-
# 1
# 2
# 3
# "Done"

# # 19..
# for i in range(1, 5):
#     if i == 2:
#         continue
#     print(i)
# else:
#     print("Completed")
# # out:-
# 1
# 3
# 4
# "Completed"

# # 20..
# for i in range(1, 5):
#     if i == 3:
#         break
#     print(i)
# else:
#     print("Completed")
# print("Outside loop")
# # out:-
# 1
# 2
# "Outside loop"

# # 21..
# for item in []:
#     print("Inside")
# else:
#     print("Else block")
# # out:-"Else block"

# # 22..
# numbers = int(input("Enter Number:"))
# target = int(input("Enter target:"))

# for n in numbers:
#     if n == target:
#         print("Found")
#         break
# else:
#     print("Not found")



# # 23..
# s = input()
# target = input()

# for ch in s:
#     if ch == target:
#         print("Character exists")
#         break
# else:
#     print("Character missing")

# # 24..
# s = input()
# target = input()

# for ch in s:
#     if ch == target:
#         print("Character exists")
#         break
# else:
#     print("Character missing")

# # 25..
# values = [2, 4, 6, 8]

# for value in values:
#     if value % 2 != 0:
#         print("Odd found")
#         break
# else:
#     print("All are even")
# # out:-"all even"

# # 26..
# for x in range(3):
#     continue
# else:
#     print("A")
# # becaause continue skip all number than else print

# for x in range(3):
#     break
# else:
#     print("B")
# # because break than first number and not code edacution again.

# for x in range(0):
#     print(x)
# else:
#     print("C")
# # because print=o and else code edacution.

# 27..
# n=input("Enter word:")



# # 28..
# for i in range(1, 4):
#     if i == 2:
#         pass
#     print(i)
# # out:-
# 1
# 2
# 3

# # 29..
# x = 10

# if x > 5:
#     pass

# print("Finished")
# # out:-"Finished"

# # 30..
# for letter in "cat":
#     pass

# print("Loop ended")
# # out:-"Loop ended"

# # 31..
# for n in range(1, 6):
#     if n % 2 == 0:
#         pass
#     print(n, end=" ")

# for n in range(1, 4):
#     if n % 2 == 0:
#         pass
#     print(n, end=" ")   

# # because pass fuction is all numebar edatution

# 32..


# # 33..
# # A..
# for i in range(1, 5):
#     if i == 3:
#         pass
#     print(i)
# # out:-
# 1
# 2
# 3
# 4

# # B..
# for i in range(1, 5):
#     if i == 3:
#         continue
#     print(i)
# # out:-
# 1
# 2
# 4

# # 34..
# for i in range(1, 6):
#     if i == 3:
#         break
#     print(i)
# # out:-
# 1
# 2

# for i in range(1, 6):
#     if i == 3:
#         continue
#     print(i)
# # out:-
# 1
# 2
# 4
# 5

# for i in range(1, 6):
#     if i == 3:
#         pass
#     print(i)
# # out:-
# 1
# 2
# 3
# 4
# 5

# # 35..
# for i in range(1, 6):
#     if i == 2:
#         continue
#     if i == 4:
#         break
#     print(i)
# else:
#     print("Finished")
# # out:-
# 1
# 3

# # 36..
# numbers = [10, -5, 20, -3, 30]
# target = 20

# for num in numbers:
#     if num < 0:
#         continue

#     if num == target:
#         print("Target found")
#         break
# else:
#     print("Target not found")


# # 38..
# for row in range(1, 4):
#     for col in range(1, 4):
#         if col == 2:
#             continue
#         if row == 3:
#             break
#         print(row, col)
#     else:
#         print("Inner loop completed")


# # 39..
# for x in input().split():
#     num = int(x)

#     if num < 0:
#         continue

#     if num % 4 == 0 and num % 6 == 0:
#         print("Found:", num)
#         break
# else:
#     print("No matching number")















































