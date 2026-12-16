import random

from brain_games.cli import welcome_user

from .logic import game


def answers():
    random_number = random.randint(1, 100)
    correct_answer = "yes" if random_number % 2 == 0 else "no"
    return random_number, correct_answer


def main():
    print("Welcome to the Brain Games!")
    user_name = welcome_user()
    rule = 'Answer "yes" if the number is even, otherwise answer "no".'
    game(rule, answers, user_name)


if __name__ == "__main__":
    main()
