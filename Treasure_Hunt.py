#Find your own Treasure
print("You are on a treasure hunt. Your mission is to find the treasure.")
Name = input("Enter Your Name : ")
print(f"Welcome {Name} to the Treasure Island")

print("Your Mission is to find the treasure")
First = input("You're at a cross road. Where do you wnat to go ? Type 'left' or 'right' : ").lower()

if First == "left":
  Second = input("You've come to a lake. There is an island in the middle of the lake . Type 'wait' for boat a. oe  'swim' to cross the lake : ").lower()

  if Second == 'wait':
    Third = input("You Arrrive at the island unharmed. There is a house with 3 doors. One red, one yellow and one blue. Which colour do you choose? : ").lower()

    if Third == 'red':
      print("It's a room full of fire. Game Over.")
      exit()

    elif Third == 'yellow':
      print("You found the treasure! You Win!")
      exit()
  
  else:
    print("You get attacked by an angry trout. Game Over.")
    exit()

else:
  print("You fell into a hole. Game Over.")
  exit()