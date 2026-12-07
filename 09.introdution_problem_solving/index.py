#q1
num1=int(input("Enter a Number:-"))
num2=int(input("Enter a Number:-"))

sum=num1 + num2

print(sum)

#q2
num=int(input("Enter a Number:-"))

if num%2==0:
    print("Even Number:")
else:
    print("Odd Number:")    

#q3
num1=int(input("Enter First Number:"))
num2=int(input("Enter Seconde Number:"))
num3=int(input("Enter Therd Number:"))

if num1<num2>num3:
    print(f"Largest Number:{num2}")
elif     num2<num1>num3:
    print(f"Largest Number:{num1}")
else:
    print(f"Largest Number:{num3}")    

#q4
age=int(input("Enter a Age:"))

if age>=18:
    print("Eligible:")
else:
    print("Not Eligibe:")    

#q5
price=float(input("Enter a price:"))

if price>=2000:
    price/100*20
    print("Give a 20% Discount;")
else:
    print("Price is 2000 low:")    

#q6
sub1=int(input("Enter a marks:"))
sub2=int(input("Enter a marks:"))
sub3=int(input("Enter a marks:"))

average=sub1+sub2+sub3/3

if average>=40:
    print("Pass")
else:
    print("Fail")