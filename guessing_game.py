from random import randint

a = randint(1, 100)

h = 0

while h < 7:
    h += 1
    number = int(input("guess number : "))

    if number == a:
        print("correct")
        break

    else:
        if number > a:
            print("Too High")
        else:
            print("Too low")

if h == 7:
    print(f"The number correct is {a}")
