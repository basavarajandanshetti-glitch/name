a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a > b:
    print("first number is greater")
elif b > c:
    print("second number is greater")
elif c > a:
    print("third number is greater")    
elif a > c:
    print("first number is greater")
elif b > a:
    print("second number is greater")
elif c > b:
    print("third number is greater")

    print(f"greatest number found is : {a}, {b}, {c}")
else:
    print("all numbers are equal")



