def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0
            return False
    return True

choice = input("1. Check single number\n2. List range\nChoose: ")

if choice == "1":
    num = int(input("Enter number: "))
    print("Prime" if is_prime(num) else "Not Prime")

elif choice == "2":
    start = int(input("Start: "))
    end = int(input("End: "))
    for n in range(start, end + 1):
        if is_prime(n):
            print(n, end=" ")