import random

# ==========================
# Hangman Game - CodeAlpha
# ==========================

words = {
    "Easy": ["apple", "tiger", "chair", "house", "table"],
    "Medium": ["python", "computer", "library", "program", "internet"],
    "Hard": ["artificial", "development", "algorithm", "internship", "dictionary"]
}

score = 0

def play_game():
    global score

    print("\n===== HANGMAN GAME =====")

    print("\nChoose Difficulty")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    choice = input("Enter choice (1-3): ")

    if choice == "1":
        level = "Easy"
        lives = 8
    elif choice == "2":
        level = "Medium"
        lives = 7
    elif choice == "3":
        level = "Hard"
        lives = 6
    else:
        print("Invalid choice! Default Easy selected.")
        level = "Easy"
        lives = 8

    word = random.choice(words[level])

    guessed = []
    wrong = []
    hint_used = False

    while lives > 0:

        display = ""

        for letter in word:
            if letter in guessed:
                display += letter + " "
            else:
                display += "_ "

        print("\nWord :", display)
        print("Lives :", lives)
        print("Wrong Letters :", " ".join(wrong))

        if "_" not in display:
            print("\n🎉 Congratulations! You guessed the word:", word)

            if level == "Easy":
                score += 10
            elif level == "Medium":
                score += 20
            else:
                score += 30

            print("Current Score:", score)
            break

        print("\nOptions")
        print("1. Guess Letter")
        print("2. Use Hint (Only Once)")

        option = input("Choose option: ")

        if option == "2":

            if hint_used:
                print("Hint already used!")
            else:
                for ch in word:
                    if ch not in guessed:
                        guessed.append(ch)
                        hint_used = True
                        print("Hint Letter:", ch)
                        break
            continue

        guess = input("Enter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Enter only one alphabet.")
            continue

        if guess in guessed or guess in wrong:
            print("Already entered.")
            continue

        if guess in word:
            guessed.append(guess)
            print("Correct!")
        else:
            wrong.append(guess)
            lives -= 1
            print("Wrong Guess!")

    else:
        print("\n💀 Game Over!")
        print("Correct Word was:", word)

while True:

    play_game()

    again = input("\nDo you want to play again? (yes/no): ").lower()

    if again != "yes":
        print("\n===================")
        print("Thanks for Playing!")
        print("Final Score:", score)
        print("===================")
        break