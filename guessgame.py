import random
jackpot=random.randint(1,100)
guess=int(input("guess the number b/w 1 and 100:"))
counter=1
while guess!=jackpot:
    if guess>jackpot:
        print("go lower")
    elif guess<jackpot:
        print("go higher")
    guess=int(input("guess the number again"))
    counter+=1
else:
    print("you guessed it right")
    print("attempts=",counter)
