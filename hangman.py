import random

def hangman():
    # Predefined list of words
    words = ["python", "hangman", "program", "computer", "science"]
    
    # Randomly choose a word
    word = random.choice(words)
    guessed = ["_"] * len(word)  # Display word with underscores
    attempts = 6  # Max incorrect guesses
    guessed_letters = []  # Track guessed letters

    print(" Welcome to Hangman!")
    print("You have 6 incorrect guesses. Good luck!\n")

    # Game loop
    while attempts > 0 and "_" in guessed:
        print("Word: ", " ".join(guessed))
        print("Guessed letters: ", " ".join(guessed_letters))
        print(f"Remaining attempts: {attempts}")
        
        guess = input("Enter a letter: ").lower()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabet letter.\n")
            continue

        if guess in guessed_letters:
            print(" You already guessed that letter.\n")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("Correct guess!\n")
            for i in range(len(word)):
                if word[i] == guess:
                    guessed[i] = guess
        else:
            print(" Wrong guess!\n")
            attempts -= 1

    # End game
    if "_" not in guessed:
        print(" Congratulations! You guessed the word:", word)
    else:
        print(" Game Over! The word was:", word)

# Run the game
hangman()
