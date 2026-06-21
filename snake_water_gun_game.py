import random
l=["snake","water","gun"]

while True:
    player=input("player name: ")
    user=input("user: ")
    computer_choice=random.choice(l)
    print(computer_choice)
    def snake_water_gun():
        if user==computer_choice:
            print("Draw")
        elif user =="snake" and computer_choice=="water":
            print(f"{player} won")
        elif user=="snake" and computer_choice=="gun":
            print("computer won")
        elif user=="water" and computer_choice=="snake":
            print("computer won")
        elif user=="water" and computer_choice=="gun":
            print(f"{player} won")
        elif user=="gun" and computer_choice=="snake":
            print(f"{player} won")
        elif user=="gun" and computer_choice=="water":
            print("computer won")
    snake_water_gun()