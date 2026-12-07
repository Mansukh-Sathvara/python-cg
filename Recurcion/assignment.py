# # Ex-1
# def show(n):
#     if n == 0:
#         print("Stop")
#         return

#     print(n)
#     show(n - 1)
#     print(n)

# show(2)

# # # out:-
# # 2
# # 1
# # Stop
# # 1
# # 2


# # Ex-2
# def total(n):
#     if n == 0:
#         return 0
#     return n + total(n-1)
# # Not output

# # EX-3
# def count(n):
#     if n == 0:
#         return

#     count(n + 1)
# count(1)    
# # Not output

# # EX-4
# def answer(n):
#     if n == 0:
#         return 0

#     n + answer(n - 1)

# print(answer(3))
# # OUT:-TypeError: unsupported operand type(s) for +: 'int' and 'NoneType'

# # EX-5
# def countdown(n):
#     if n == 0:
#         print("Done!")
#         return
#     print(n)
#     return countdown(n-1)
# countdown(3)


# # Ex-6
# def count_up(n):
#     if n == 5:
#         return
#     print(n)
#     count_up(n + 1)
# count_up(1)

# # Ex-7
# def count_sum(n):
#     if n == 0:
#         return 0
#     return n + count_sum(n - 1)

# print(count_sum(n=int(input("ENter a sum of the number:"))))

# # Ex-8
# def count_fect(n):
#     if n < 0:
#         print("ValueError")

#     if n == 0 or  n == 1:
#         return 1
    
#     return n * count_fect(n-1)      ## count_fect(n-1) aa yad rakhvanu 
    
# print(count_fect(1))

# # Biji meathord
# def factorial_iterative(n):
#     if n < 0:
#         raise ValueError("Factorial is not defined for negative numbers.")
#     result = 1
#     for i in range(2, n + 1):
#         result *= i
#     return result

# print(factorial_iterative(5))  # Output: 120

# # Ex-9
# def digit_sum(n):
#     if n == 0:
#         return 0
#     return n % 10 + digit_sum(n // 10) 
# print(digit_sum(n=int(input("ENter a Number:"))))

# # Ex-10
# def power(n, exponent):
#     if exponent == 0:
#         return 1

#     result = 1
#     for i in range(exponent):
#         result *= n             # <============= [Most imp think trik]
#     return result

# print(power(2, 5))

# #/////////////////////////

# def power(n, exponent):
#     if exponent == 0:
#         return 1
#     if exponent < 0:
#         print ("ValueError")
#     return n * power(n, exponent - 1)

# print(power(2, 5))

# Ex-11
# def count_digit(n):
#     if n == 0:
#         return 1
#     if n < 10:
#         return 1
#     return 1 + count_digit(n // 10)
# print(count_digit(100))

# # Ex-12
# def reverse_str(n):
#     if len(n) <= 1:
#         return n
#     return n[-1] + reverse_str(n[:-1])

# print(reverse_str("str"))

# # EX-13
# def fibonacci(n):
#     if n == 0:
#         return 0
#     if n == 1:
#         return 1
#     return fibonacci(n-1) + fibonacci(n-2)
# print(fibonacci(3))

# # EX-14
# max = 0
# def max_digit(n):
#     global max
#     if n == 0:
#         return max
#     last=n%10
#     if last > max :
#         max=last
#     return max_digit(n // 10) 
# print(max_digit(4729))  # 9
 


# #15..
# def mystery(n):
#     if n <= 1:
#         return n
  
#     return mystery(n - 1) + mystery(n - 2)
# print(mystery(4))

# # here the base case is that if n<=1:
# #                                return n
# # that means if n=1 then it would print 1
# # same case for 0 it would print 0

# ### Fibonacci Recursion Explanation

# # Aapde `mystery(n)` function ma `mystery(n-1) + mystery(n-2)` lakhyu che. Etle function call thay tyare `n-1` ane `n-2` banne separately calculate thase. For example, jo `n = 2` hoy toh `mystery(2-1) + mystery(2-2)` thase, etle `mystery(1) + mystery(0)` aavse, `mystery(1) + mystery(1)` nahi. Ahiya `mystery(1)` return `1` aapse ane `mystery(0)` return `0` aapse. So `mystery(2) = 1 + 0 = 1`.

# # Pan jo `n = 3` hoy toh `mystery(3) = mystery(2) + mystery(1)` thase. Have `mystery(2)` ne expand kariye toh `(mystery(1) + mystery(0)) + mystery(1)` thase. Ahiya be vaar `mystery(1)` aave che, pan e `mystery(3)` ni calculation ma aave che, `mystery(2)` ma nahi.

# # **Remember:** `n-1` ane `n-2` alag calculations che. Banne ma same value aavti nathi. Python recursion ma function ni andar function call thay che ane pachhi returned values add thay che.

#SECTION C...


# # 16.....
# def factorial(n):
#     if n == 0:
#         return 1

#     return n * factorial(n - 1)
# print(factorial(0))


# #17...
# def stop_at_zero(n):
#     if n == 0:
#         return

#     print(n)
#     return stop_at_zero(n - 1)

# stop_at_zero(5)



# count = 0
# def fun(n,count):
    
#     if n == count:
#         return
#     count += 1                                # make a fram
#     print(count)
#     fun(n,count)
# fun(4,count)


# squre = lambda number: number * number 
# print(squre(5))


# check_num = lambda marks :"Fail" if marks < 35 else "PAss" "A" if  marks >90 else "B" 
# print(check_num(75))
