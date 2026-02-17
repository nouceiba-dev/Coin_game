import random
print("Welcome to the Coin Guessing Game!")
print("Choose a method to toss the coin:")
print("1.Using random.randint()")
print("Using random.random()")
choice = input("Enter your choice (1 or 2):")
if choice == "1":
    random_number = random.random()
    if random_number >= 0.5:
        coputer_result = "Heads"
    else :
        coputer_result = "Tails"
elif choice == "2":
    if random.randint(0,1) :
        computer_result = "Heads"
    else: 
         computer_result = "Tails"  
else:
    print("Invalid choice.Please select either 1 or 2")

user_choice = input("Enter your Guess(Heads or Tails)")
if  user_choice.lower() == computer_result.lower():
    print("Congratulations!You Won")
else:
    print("Sorry!You lost") 
    print(f"The computer coin results was:{computer_result}")