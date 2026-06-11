import random
playing=True
number=str(random.randint(0,9))
print("I will generate a number a number from 0to9 ,and u have to guess one digit at a time. ")
print("The game ends when u get 1 hero!")

while playing:
    guess=input("Give me your best guess\n")
    if number==guess:
        print("U win the game")
        print("The number was",number)
        break
    else:
        print("your guess isn't right ,try again.\n")
        