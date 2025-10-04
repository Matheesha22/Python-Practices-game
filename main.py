import random

score = 10
randomNumber =  random.randint(1,10)
while True:
    userNumberInput = int(input("guess:"))

    if userNumberInput == randomNumber:
        print("you guessed it right" +
               "Your score is: " + str(score))
    else:
        print("bad luck, the number was " + str(randomNumber) )
        score-=1
        if score == 0:
            print("game over")