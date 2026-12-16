import random

from brain_games.cli import welcome_user

from .logic import game


def answers():
    first = random.randint(0, 100)
    second = random.randint(0, 100)
    question = f"{first}  {second}"
    while second != 0:
        temp = first
        first = second
        second = temp % second
    correct_answer = first
    return question, str(correct_answer) 


def main():
    print("Welcome to the Brain Games!")
    user_name = welcome_user()
    rule = 'Find the greatest common divisor of given numbers.'
    game(rule, answers, user_name)


if __name__ == "__main__":
    main()