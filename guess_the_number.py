import random
Easy_level_attempts = 10
Hard_level_attempts = 5
def set_difficulty(level_chosen):
    level_chosen = level_chosen.lower()
    if level_chosen == 'easy':
        return Easy_level_attempts
    elif level_chosen == 'hard':
        return Hard_level_attempts
    else:
        return None
def check_answer(guessed_number, answer, attempts):
    if guessed_number < answer:
        print("Your guess is too low.")
        return attempts - 1
    elif guessed_number > answer:
        print("Your guess is too high.")
        return attempts - 1
    else:
        print(f"Your guess is right! The answer was {answer}.")
        return None  
def game():
    print("Let me think of a number between 1 and 50")
    answer = random.randint(1, 50)
    level = input("Choose level of difficulty (Easy or Hard): ")
    attempts = set_difficulty(level)

    if attempts is None:
        print("You entered a wrong difficulty level. Play again!!!")
        return
    guessed_number = 0
    while guessed_number != answer:
        print(f"You have {attempts} attempts remaining.")
        guessed_number = int(input("Guess a number: "))
        attempts = check_answer(guessed_number, answer, attempts)

        if attempts is None:
            return
        elif attempts == 0:
            print(f"You are out of guesses. You lose! The number was {answer}.")
            return
        else:
            print("Guess again.")
game()
