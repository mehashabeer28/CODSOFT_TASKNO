import random
choices = ["rock","paper","scissors"]

while True:
     user = input("Enter rock,paper or scissors: ").lower()
     if user not in choices:
       print("Invalid choice! Please try again")
       continue
     computer = random.choice(choices)

     print("User choice:", user)
     print("Computer choice:", computer)

     if user == computer:
       print("it's a tie")

     elif (user == "paper" and computer == "rock") or \
     (user == "rock" and computer == "scissors") or \
     (user == "scissors" and computer == "paper"):
         print("You win")

     else:
        print("Computer wins")

     play_again = input("Do you to play again? (Yes/No): ").lower()

     if play_again != "yes":
        print("Thanks for playing")
        break