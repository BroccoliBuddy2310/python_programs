# GCD of 2 Numbers
a = int(input("Enter first number:"))
b = int(input("Enter second number:"))

while b != 0:
    a,b = b,a % b

print("GCD is: ", a)


# Fibonacci series
n = int(input("Enter number of terms: "))
a,b = 0,1

for i in range(n):
    print(a, end=" ")
    a,b = b,a + b


# Prime Number
num = int(input("Enter number: "))

if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print("Not Prime")
            break
        else:
            print("Prime")
    else:
        print("Prime")