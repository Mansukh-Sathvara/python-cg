                                                # # #  Assignment  # # #

# # EX-1
# num = [12, 7, 19, 4, 25]
# print(num[0])
# print(num[4])

# # EX-2
# color = ["red", "blue", "green" ,"yellow"]
# print(color[2])

# # EX-3
# food= ["bread" ,"rice", "pasta", "soup" ,"salad"]
# print(food[3])

# # EX-4
# num = [60 ,75 ,80, 90]
# num[1]=85
# print(num)

# # EX-5
# nums = [3 ,6 ,9 ,12 ,15 ,18]
# print(nums[0:3])

# # EX-6
# cracter = ["a","b","c","d","e"]
# print(cracter[2:])

# # EX-7
# num = [2 ,4 ,6 ,8 ,10 ,12 ,14]
# print(num[::2])

# # EX-8
# chr = ["p","y","t","h","o"]
# print(chr[::-1])

# # EX-9
# num = [5,10,15]
# num.append(20)
# print(num)

# # EX-10
# num = [1,2,3]
# num.extend([4,5])
# print(num)

# # EX-11
# num  = [4 ,2, 4 ,7 ,4 ,9]
# print(num.count(4))
# # print(num)  # NOt workebal

# # EX-12
# num = [8,3,10,1,6]
# num.sort()
# print(num)
# # print(num.sort()) # Not worked

# # EX-13
# num = [
#     [11,12,13],
#     [21,22,23]
# ]
# print(num[1][0])

# # EX-14
# matrix = [
#     [1,2,3],
#     [4,5,6]
# ]
# for row in matrix:
#     row_sum = 0
#     for column in row:
#         # print(column) 
#         row_sum += column
#     print(row_sum)

# # EX-15
# a=[
#     [1,2],
#     [3,4]
# ]

# b = [
#     [5,6],
#     [7,8]
# ]

# result = [
#     [0,0],
#     [0,0]
# ]

# for i in range(len(a)):
#     for j in range(len(b[0])):
#         for k in range(len(b)):
#             result[i][j] += a[i][k] * b[k][j]

# for row in result:
#     print(row)


# # # INPUT IN MATRIX # # #


# row = int(input("Enter row no."))
# col = int(input("Enter col no."))
# matrix = []
# for i in range(row):
#     lst = []
#     for j in range(col):
#         element=int(input("Enter element at {i,j}"))
#         lst.append(element)
#     matrix.append(lst)
# for i in range(row):
#     for j in range(col):
#         print(matrix[i][j],end = " ")
#     print()            


                            # # # Practice Questions # # #
# # EX-1
# num = [1,2,3,4,5]
# print(num[0])
# print(num[4])

# # EX-2
# num = [1,2,3,4,5]
# num[1]=200
# print(num)

# # EX-3
# num = [1,2,3,4,5]
# for i in num:
#     print(i)

# # Ex-4
# num = [1,2,3,4,5]
# num.append(10)
# print(num)
# num.insert(1,200)
# print(num)
# num.extend([100])
# print(num)

# # EX-5
# num = [1,2,3,4,5]
# num.remove(2)
# print(num)
# num.pop()
# print(num)

# # EX-6
# fruits = ["MANGO","BANANA","KIWI","WATERMELON","PAINEPAL"]
# print("MANGO" in fruits)

# # EX-7
# num = [1,2,358,8]
# print(len(num))

# #EX-8
# num = [1,2,3,4,5,6,7,8,9,10]
# print(num[0:5])

# # EX-9
# num = [1,2,3,4,5,6]
# print(num[::2])

# # EX-10
# num = [1,2,3,4,5,6]
# num.reverse()
# print(num)

# # EX-11
# num = [
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]
# print(num[1][1])

# # EX-12
# num = [
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]
# for i in range(3):
#     for j in range(3):
#         print(num[i][j], end=" ")
#     print()

# # EX-13
# matrix = [
#     [1, 2],
#     [3, 4]
# ]

# total = 0

# for row in matrix:
#     for element in row:
#         total += element

# print("Sum of all elements:", total)
        
# # EX-14
# matrix1 = [
#     [1, 2],
#     [3, 4]
# ]

# matrix2 = [
#     [5, 6],
#     [7, 8]
# ]

# result = [[0, 0],
#          [0, 0]]

# for i in range(2):
#     for j in range(2):
#         result[i][j] = matrix1[i][j] + matrix2[i][j]

# print("Sum of two matrices:")

# for row in result:
#     for element in row:
#         print(element, end=" ")
#     print()