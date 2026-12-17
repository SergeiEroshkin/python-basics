"""Ask for a number and report whether it is even or odd."""


def main():
    print("Welcome to Sergei's script. It helps you to define number type.")
    number = int(input("Please provide your number: "))
    print("Even number" if number % 2 == 0 else "Odd number")
    print("Thank you for using our amazing script")


if __name__ == "__main__":
    main()
