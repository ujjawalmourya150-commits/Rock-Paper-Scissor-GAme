import random
Game=["stone","paper","scissor"]
Computer_choice=random.choice(Game)

User=input("Welcome to the rock paper scissor game:\nChoose Stone, Paper, Scissor: \n").lower()

if User==Computer_choice:print("\ntie")
elif User=="stone":
    if Computer_choice=="paper":print("\nyou lose")
    elif Computer_choice=="scissor":print("\nyou win")
    else:print("Error")
elif User=="paper":
    if Computer_choice=="scissor":print("\nyou lose")
    if Computer_choice=="stone":print("\nyou win")
    else:print("Error")
else :
    if Computer_choice=="stone":print("\nyou lose")
    elif Computer_choice=="paper":print("\nyou win")
    else:print("Error")
print("The computer chooses: "+Computer_choice)