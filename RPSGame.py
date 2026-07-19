import random

while True:
    print("\n===== Rock Paper Scissors =====")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")

    user = int(input("Enter your choice (1-3): "))

    if user not in [1, 2, 3]:
        print("Invalid Choice!")
        continue

    choices = ["Rock", "Paper", "Scissors"]

    computer = random.randint(1, 3)

    print("You chose:", choices[user - 1])
    print("Computer chose:", choices[computer - 1])

    if user == computer:
        print("Draw!")
    elif (user == 1 and computer == 3) or \
         (user == 2 and computer == 1) or \
         (user == 3 and computer == 2):
        print("You Hacked The Computer !")
    else:
        print("Computer Wins!")

    again = input("\nDo you want to play again? (y/n): ")

    if again.lower() != "y":
        print("Thanks for playing!")
        break