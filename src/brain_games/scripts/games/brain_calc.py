import random

from brain_games.cli import welcome_user

from .logic import game


def answers():
    first = random.randint(1, 25)
    second = random.randint(1, 25)
    operations = ['+', '-', '*']
    operation = operations[random.randint(0, 2)]
    question = f'{first} {operation} {second}'
    if operation == '+':
        correct_answer = first + second
    elif operation == '-':
        correct_answer = first - second
    elif operation == '*':
        correct_answer = first * second
    return question, str(correct_answer)


def main():
    print("Welcome to the Brain Games!")
    user_name = welcome_user()
    rule = 'What is the result of the expression?'
    game(rule, answers, user_name)


if __name__ == "__main__":
    main()