from random import randint

MIN_DICE = 1
MAX_DICE = 6

def get_dice_roll():
    tuple = (randint(MIN_DICE, MAX_DICE), randint(MIN_DICE, MAX_DICE))

    return tuple


def main():
    while True:
        answer = input("Roll the dice? (y/n): ").lower().strip()

        # if not answer:
        #     print("Invalid choice!")
        #     continue

        if answer.isspace():
            print("Invalid choice!")
            continue

        if answer.startswith("y"):
            print(get_dice_roll())
        elif answer.startswith("n"):
            print("Thanks for playing")
            break
        else:
            print("Invalid choice!")


main()