import random

def main():
    
    print('Answer "yes" if the number is even, otherwise answer "no".')

    count = 0

    while count < 3:
        random_number = random.randint(1, 100)
        print(f'Question: {random_number}')
        answer = input()

        number = random_number % 2
        correct_answer = "yes" if number == 0 else "no"

        if answer == correct_answer:
            print("Correct!")
            count += 1
        else:
            print(f"{answer} is the wrong answer ;(. The correct answer was {correct_answer}")
            print("Let's try again")
            break

        if count == 3: print("Congratulations!")

if __name__ == "__main__":
    main()