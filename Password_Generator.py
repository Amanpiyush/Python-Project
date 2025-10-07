import random
import string

print("WELCOME TO PYTHON PASSWORD GENERATOR!")
Letter = input("How many letter would you like to have in your password : ")
Number = input("How many number would you like to have in the password  : ")
Symbol = input("How many symbol would you like to have in the password  : ")

Alphabet = string.ascii_letters
print(Alphabet)

Digit = string.digits
print(Digit)

Characters = string.punctuation
print(Characters)

password_List = []

for char in range(1, int(Letter) + 1):
  password_List.append(random.choice(Alphabet))

for num in range(1, int(Number) + 1):
  password_List.append(random.choice(Digit))

for sym in range(1, int(Symbol) + 1):
  password_List.append(random.choice(Characters))

random.shuffle(password_List)

password = ""
for char in password_List:
  password += char      
print("The password is : " + password)








