import random

from brain_games.cli import welcome_user

from .logic import game


def element(start, index, step):
    currentElement = start + index * step
    return currentElement


def answers():
    question = ""
    step = random.randint(1, 8)
    start = random.randint(1, 100)
    miss = random.randint(0, 9)
    for i in range(10):
        number = element(start, i, step)
        if i == miss:
            question += "...  "
            correct_answer = number
        else:
            question += str(number) + " "
    return question, str(correct_answer)


def main():
    print("Welcome to the Brain Games!")
    user_name = welcome_user()
    rule = "What number is missing in the progression?"
    game(rule, answers, user_name)


if __name__ == "__main__":
    main()