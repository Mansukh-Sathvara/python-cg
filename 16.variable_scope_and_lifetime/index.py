# # Ex-1
# def fuction():
#     city="Kalol"
#     print(city)

# fuction()

# # Ex-2
# school = "coddinggita"
# def show_school():
#     print(school)
# show_school()

# # Ex-3
# if True:
#     var="Hello"
# print(var)    

# # Ex-4
# i = 0

# while i < 3:
#     variabal="World"
#     i += 1 
# print(variabal)

# # Ex-6
# value = 100
# def test():
#     value = 200
#     print(value)
# test()
# print(value)
# # out=200
#   #   100  

# # Ex-7
# clicks = 0
# def click():
#     clicks += 1
# # out = Not exucut

# # Ex-8
# name = "Asha"
# def show():
#     print(name)
#     name = "Ravi"
# show()
# # out = UnboundLocalError: 

# # ex-9
# def outer():
#     variabal = "Global"
#     def inner():
#         # variabal = "Local"
#         print(variabal)
#     inner()
# outer()        


# # Ex-10
# def create_scores():
#     scores = [80, 90]
#     return scores

# my_scores = create_scores()
# my_scores.append(95)
# my_scores[0] = 85

# print(my_scores)


# # EX-11
# def outer():
#     count = 0

#     def inner():
#         nonlocal count
#         count += 1
#         print(count)

#     return inner

# counter = outer()
# counter()
# counter()
# counter()

# # EX-12
# x=1
# def outer():
#     x=2
#     def inner():
#         x=3
#         print(x)
#     inner()
#     print(x)
# outer()
# print(x)        


# Note:-Qustion 5,13,14,15 are wrriting in note book












