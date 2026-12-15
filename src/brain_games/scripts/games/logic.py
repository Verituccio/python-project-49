from brain_games.cli import welcome_user


def game(rule,answers,user_name):
    print(rule)
    for i in range(3):
        question, correct_answer = answers()
        print(f'Question: {question}')
        answer = input("Your answer: ")
        if answer == correct_answer:
            print("Correct!")
        elif answer != correct_answer:
            print(f"'{answer}' is the wrong answer ;(. The correct answer was '{correct_answer}'")
            print(f"Let's try again, {user_name}")
            return
    print(f"Congratulations, {user_name}!")