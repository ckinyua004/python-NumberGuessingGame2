import random
import math

lower_bound = int(input("Enter lower bound: "))
upper_bound = int(input("Enter upper bound: "))

random_num = random.randint(lower_bound, upper_bound)
total_chances = math.ceil(math.log(upper_bound - lower_bound + 1, 2))

print("You have total chances:", total_chances)

count = 0
while count < total_chances:
    count += 1
    guess = int(input("Guess a number: "))

    if guess == random_num:
        print("🎉 Congratulations! You did it in", count, "tries.")
        break
    elif guess < random_num:
        print("Too low!")
    else:
        print("Too high!")

if count == total_chances and guess != random_num:
    print("sorry, you ran out of chances.")
    print("The correct number was:", random_num)
