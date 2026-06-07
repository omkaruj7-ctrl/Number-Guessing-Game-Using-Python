import random

secret = random.randint(1, 20)

while True:

    guess = int(input("Guess the number (1-20): "))

    difference = abs(secret - guess)

    if guess == secret:
        print("Correct Guess!")
        break

    elif difference <= 2:
        print("Very Close!")

    elif difference <= 5:
        print("Close!")

    else:
        print("Far Away!")
