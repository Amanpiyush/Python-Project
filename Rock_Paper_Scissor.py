import random
print('WHAT DO YOU CHOOSE? 1. ROCK 2. PAPER 3. SCISSORS')
user_choice = int(input("Enter a Number : "))
if user_choice == 1:
    print("""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""")
elif user_choice == 2:
    print("""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
""")
    
elif user_choice == 3:
    print("""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
""")
    
else:
    print("You Have a Invalid Number, You Lose")

print("COMPUTER CHOOSE : ")

Choice = random.randint(1, 3)
if Choice == 1:
    print("""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""")
elif Choice == 2:
    print("""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
""")
    
elif Choice == 3:
    print("""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
""")

if user_choice == 1 and Choice == 3 :
    print("You WIN")

elif user_choice == 2 and Choice == 1:
    print("You WIN")

elif user_choice == 3 and Choice == 1:
    print("You LOSE")

elif user_choice == Choice:
    print("It is a DRAW")

