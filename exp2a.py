num = int(input("Enter a number: "))

# The loop will continue until the user enters -1
while num != -1:
    # Check if the number is greater than 1 (it must be a valid candidate for prime/composite check)
    if num > 1:
        # Check if the number is divisible by any number other than 1 and itself
        for i in range(2, (num // 2) + 1):
            if num % i == 0:  # If num is divisible by i, it’s composite
                print(num, "is a composite number.")
                break
        else:
            print(num, "is a prime number.")
    else:
        # Numbers less than or equal to 1 are neither prime nor composite
        print(num, "is not a valid number for prime/composite check.")

    # Ask for a new number, or to exit by entering -1
    num = int(input("Enter another number (or -1 to quit):"))
