num = int(input("enter a number greater than 1:- "))
factors = [i for i in range(1, num + 1) if num % i == 0]

print(f"factors of {num}:- {factors}")
if len(factors) == 2:
    print(f"{num} is a prime number!!")
else:
    print(f"{num} is a composite number.")
