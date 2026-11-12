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



#  Question no. 7


