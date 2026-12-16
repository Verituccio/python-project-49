import random

from brain_games.cli import welcome_user

from .logic import game


def answers():
    number = random.randint(1, 100)
    if number % 2 != 0 and number % 3 != 0 and number % 5 != 0 and number % 7 != 0:
        correct_answer = "yes"
    elif number == 7 or number == 5 or number == 3 or number == 2:
        correct_answer = "yes"
    else:
        correct_answer = "no"
    question = f"{number}"
    return question, correct_answer


def main():
    print("Welcome to the Brain Games!")
    user_name = welcome_user()
    rule = 'Answer "yes" if given number is prime. Otherwise answer "no".'
    game(rule, answers, user_name)


if __name__ == "__main__":
    main()