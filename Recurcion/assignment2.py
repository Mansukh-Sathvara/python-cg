# # EX-1
# def message(n):
#     if n <= 0:
#         return 
#     print("Hello")
#     return message(n-1) 
# message(n=int(input("Enter Number:")))

# # EX-2
# def even_number(first,second):
#     if first > second:
#         return
#     if first % 2 == 0:
#         print(first)
#     return even_number(first+1,second)    
# even_number(1,10)    

# # Ex-3
# def count_sum(n):
#     if n <= 0:
#         return 0
#     if n%2 != 0:
#         return n + count_sum(n-2)
#     return count_sum(n-1)
# print(count_sum(7))

# # EX-4
# def target(n):
#     if n < 10:
#         return n
#     if n >= 10:
#         return target(n%10) + target(n//10)
# print(target(52525))




