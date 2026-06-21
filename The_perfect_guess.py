
while True:
    print("New Game Started")
    import random
    secret_number=random.randint(1,50)
    count=0
    while True:

        user_guess=int(input("guess a number: "))
        count =count+1
        if user_guess>secret_number:
            print("its higher")
        elif user_guess<secret_number:
            print("its lower")
        elif user_guess==secret_number:
            print("Perfect Guess. you wonnnnnn")
            break
    print(count)