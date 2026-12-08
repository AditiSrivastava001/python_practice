# Question no. 1 

n = int(input("Enter a number: "))

for i in range(1, 11):
    print(f"{n} X {i} = {n * i}")

# Question no. 2

l = ["Aditi", "Priya", "Suhani", "Surbhi", "Kavita"]

for name in l:
    if(name.startswith("S")):
        print(f"Hello {name}")

# Question no. 3

n = int(input("Enter a number: "))

i = 1

while(i<11):
    print(f"{n} X {i} = {n * i}")
    i += 1

#  Question no. 4

n = int(input("Enter a numer: "))

for i in range(2, n):
    if(n%i) == 0:
        print("Number is not print")
        break

else:
    print("Number is prime")

#  Question no. 5

n = int(input("Enter the number: "))
i = 1
sum = 0

while(i<=n):
    sum += i
    i +=1

print(sum)

#  Question no. 6

n = int(input("Enter the number: "))
product = 1
for i in range(1, n+1):
    product = product * i

print(f"The factorial of {n} is {product} ")

#  Question no. 7

n = int(input("Enter the number: "))
for i in range(1, n+1):
    print(" "* (n-1), end="")
    print("*"* (2*i-1), end="")
    print("")
