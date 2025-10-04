import random

score = 10
randomNumber =  random.randint(1,10)
while True:
    userNumberInput = int(input("guess:"))

    if userNumberInput == randomNumber:
        print("you guessed it right\n" +
               "Your score is: " + str(score))
        break
    else:
        print("bad luck,try again" )
        score-=1
        if score == 0:
            print("game over")
        break