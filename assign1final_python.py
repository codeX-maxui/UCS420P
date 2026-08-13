#ques1.1
name = "Aditya"
print(name)
print(name)
print(name)



#ques2.1
num1 = 100
num2 = 200
num3 = 300
result = num1 + num2 + num3
print("Sum of three numbers:", result)


#ques2.2
str1 = "Hello"
str2 = " "
str3 = "World"
concatenated = str1 + str2 + str3
print("Concatenated string:", concatenated)



#ques4.1
print("Table of 7:")
for i in range(1, 11):
    print("7 x", i, "=", 7 * i)

print("\nTable of 9:")
for i in range(1, 11):
    print("9 x", i, "=", 9 * i)


#ques4.2
n = int(input("\nEnter a number to print its table: "))
for i in range(1, 11):
    print(n, "x", i, "=", n * i)


#ques4.3
n = int(input("\nEnter a number to find sum from 1 to n: "))
sum_numbers = 0
for i in range(1, n + 1):
    sum_numbers = sum_numbers + i
print("Sum of numbers from 1 to", n, "is:", sum_numbers)


# Assignment 5.1: 
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))
maximum = max(num1, num2, num3)
print("Maximum among three numbers is:", maximum)

# Assignment 5.2:
n = int(input("\nEnter a number n: "))
sum_divisible = 0
for i in range(1, n + 1):
    if i % 7 == 0 and i % 9 == 0:
        sum_divisible += i
print("Sum of numbers divisible by both 7 and 9 from 1 to", n, "is:", sum_divisible)

# Assignment 5.3: 
n = int(input("\nEnter a number n: "))
sum_primes = 0
for num in range(2, n + 1):
    is_prime = True
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        sum_primes += num
print("Sum of prime numbers from 1 to", n, "is:", sum_primes)

#ques6.1
def sum_odd_numbers(n):
    total = 0
    for i in range(1, n + 1):
        if i % 2 != 0:
            total += i
    return total

n = int(input("Enter a number n: "))
result = sum_odd_numbers(n)
print("Sum of odd numbers from 1 to", n, "is:", result)



#ques6.2
def is_prime(num):
    if num < 2:
        return False
    for i in range(2, num):
        if num % i == 0:
            return False
    return True

def sum_prime_numbers(n):
    total = 0
    for i in range(2, n+1):
        if is_prime(i):
            total += i
    return total

n = int(input("\nEnter a number n: "))
result = sum_prime_numbers(n)
print("Sum of prime numbers from 1 to", n, "is:", result)

