import random

def play_game():
    number = random.randint(1, 100)
    attempts = 5

    for _ in range(attempts):
        guess = int(input("Guess the number (1-100): "))
        if guess == number:
            print("Correct!")
            return
        elif guess > number:
            print("Too High!")
        else:
            print("Too Low!")

    print("Game Over! Number was:", number)

if __name__ == "__main__":
    play_game()
