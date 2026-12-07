# # 1..
# n=int(input("Enter Number:"))
# i = 0
# while True:
#     num=int(input("Enter Target Number:"))
#     i += 1
#     if n == num:
#         print("Corect") 
#         break
#     else:
#         print("Incorect")
#         break   

# # 2..
# number = int(input("Enter an integer greater than 0: "))

# while number <= 0:
#     print("Invalid input! Please enter a number greater than 0.")
#     number = int(input("Enter an integer greater than 0: "))

# print(f"Accepted number: {number}")


# # 3..
# age = int(input("Enter your age (0 to 120): "))

# while age < 0 or age > 120:
#     print("Error: Age must be between 0 and 120.")
#     age = int(input("Enter your age (0 to 120): "))

# print(f"Accepted age: {age}")

# # 4..
# choice = 0

# while choice < 1 or choice > 4:
#     print("\n--- Menu ---")
#     print("1. View profile")
#     print("2. Edit profile")
#     print("3. Settings")
#     print("4. Exit")
    
#     choice = int(input("Enter your choice (1-4): "))
    
#     if choice < 1 or choice > 4:
#         print("Invalid choice! Please select an option between 1 and 4.")

# print(f"You selected option: {choice}")

# # 5..
# password=input("Enter passwword:").strip()

# i = 0
# while True:
#     i += 1
#     if len(password) < 8:
#         print("Corect Password")
#         break
#     else:
#         print("Incorect password")

# # 6.. Dout..ahiya 45 pase condition true thay che.
# temperature = float(input("Enter a temperature between -20 and 45: "))

# while temperature < -20 or temperature > 45:                                 ## ahiya condition aevi che ke temparecher 45 thiy vadhare hoy                                                                                          #    
#     temperature = float(input("Enter a temperature between -20 and 45: "))
#     print("Error: Temperature must be between -20 and 45.")
#     # temperature = float(input("Enter a temperature between -20 and 45: "))

# print(f"Accepted temperature: {temperature}")

# # 7..
# balance=5000
# print(f"current balance:${balance}")
# withdrawal = int(input("Enter withdrawal Balance:"))

# while withdrawal <= 0 or withdrawal > balance:
#     print("Error:Invalid withdrawal amount:")
#     withdrawal = int(input("Enter withdrawal Balance:"))

# balance -= withdrawal

# print("withdrawal successful!")
# print(f"Upadated Balance:${balance}")


# # 8..
# name=input("Enter Valid User Name:").strip()

# while len(name) < 5 or len(name) == "" or " " in name:
#     print("Error:Invalid Username")
#     name=input("Enter Valid User Name:").strip()

# print("Upadated Username successful !")

# # 9..
# number=int(input("Enter a Number:"))

# while number % 3 != 0 or number % 5 != 0 or number == 0:    ## ahiya last condition ma number <= 0 (ano matlab aem che ke abhadhiy condition hoy to loop under jay che)
#     print("Error:Invalid Number")
#     number=int(input("Enter a Number:"))

# print("Corect Number")

# # 10..
# corrrect_pin=2468
# pin=int(input("Enter correct pin:"))
# i = 1

# while pin != 2468 :
#     print("Error")
#     pin=int(input("Enter correct pin:"))




# def ass(a,b):
#     total=a+b
#     difference=a-b
#     print(total,difference)
#     return a , b
# print(ass(10,5))  

# n="colofduty"

# for i in n:
#     if n == "duty":
#         print("correct")
#         break
# else:
#     print("Incorrect")


# def divisible(d,c,/,*,a,b):
#     return a/b , c+d
# print(divisible(14,15,a=10,b=2))


# def create_user(name, *, age, city):
#     return f"{name}, age {age}, from {city}"

# print(create_user("Asha", age=20, city="Pune"))


# def add(d,k,p,*args,**kwargs):
#     print(args,kwargs)
#     print(d,k,p)
#     print(type(args))
#     print(type(kwargs))
# # add()
# add(10,20,30,40,88,99,a=50, b=20, c=30)


# def deafauit_arg(a, b=10):
#     print(a, b)

# deafauit_arg(15, b=30)
# deafauit_arg(15)

# def keyword(a,b):
#     print(a,b)
# keyword(a=10,b=20)    

# def one_value():
#     return 10

# def two_values():
#     return 10, 20

# print(one_value())   # 10
# print(two_values())  # (10, 20)

# def create_user(name, *, age, city):
#     return f"{name}, age {age}, from {city}"

# print(create_user("Asha", age=20, city="Pune"))



# def introduce(name, age):
#     print(f"{name} is {age} years old.")

# person = {"name": "Asha", "age": 20}
# introduce(**person)
   
# def display(name, age, city="Unknown"):
#     print(name, age, city)

# args = ["Asha", 20]
# options = {"city": "Pune"}

# display(*args, **options)
# # Asha 20 Pune

# text = "hello world"
# words = text.split()
# print(words[0])

# message = "Hello"
# def greet():
#     message = "Hello"
#     print(message)
# greet()
# print(message)

# items = []

# def reset_items():
#     global items
#     items = []

# reset_items()

# name = "Rahul"
# age = 20

# print(f"My name is {name} and I am {age} years {age} old.")

# n=("aabbbc".strip())
# count=0
# i = len(n)
# print(i)
# while  i >= 0:
#     i += 1
#     if i == "a":
#         print("a",count)
        
#     i += 1    

# text = "97420"

# if "420" in text:
#     print("Caught")
# else:
#     print("Escaped")

# n=input("Enter a string:")
# i=input("Enter a substring:")
# if i in n:
#     print("correct")
# else:
#     print("incorrect")

# n = input("Enter number:").lower()
# counta = 0
# counti = 0
# counte = 0
# counto = 0
# countu = 0

# for i in n:
#     if i == "a":
#         counta += 1
#     elif i == "i":
#         counti += 1
#     elif i == "e":
#         counte += 1
#     elif i == "o":
#         counto += 1
#     elif i == "u":
#         countu += 1

# if "a" in n:
#     print("a", counta)
# if "i" in n:
#     print("i", counti)
# if "e" in n:
#     print("e", counte)
# if "o" in n:
#     print("o", counto)
# if "u" in n:
#     print("u", countu)


n = input("Enter number:").lower()
count=97

for i in n:
    if i == chr("a"):
        print("a",count)



















# n = input("Enter a str:").lower()
# vowels = "aeiou"
# count = {v: 0 for v in vowels}

# for ch in n:
#     if ch in vowels:
#         count[ch] += 1

# for v in vowels:
#     if count[v] > 0:
#         print(v, count[v])


