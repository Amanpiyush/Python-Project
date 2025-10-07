# print(type(23.56))
# print(type(123))
# print(type("Hello"))
# print(type(True))

# #Type Conversion
# Num1 = str(123)
# Num2 = str(234)
# print((Num1 + Num2))


# #Find The Error
# print("Number of letters in Name : " )
# print(len(input("Enter your Name : ")))

#Tip Claculator Project
print("Welcome to TIP calaculator")
Total = int(input("Enter the Total Bill : "))
Tip = int(input("How Much Tip you wnat give ? 10, 12 or 15 : "))
People = int(input("How many people to split the Bill ? "))
Pay = Total * ( Tip / 100 )
Total_Cost = Pay + Total
Final = Total_Cost / People
print(f"Each person should pay : {Final}")