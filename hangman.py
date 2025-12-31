import random

class WordSelector:
    

    def __init__(self):
        self.words = [
            "python", "developer", "hangman", "object", "class",
            "inheritance", "encapsulation", "function", "variable"
        ]

    def get_word(self):
        return random.choice(self.words).lower()


class GameState:
    
    def __init__(self, word, max_attempts=6):
        self.word = word
        self.max_attempts = max_attempts
        self.remaining_attempts = max_attempts
        self.guessed_letters = set()
        self.correct_letters = set(word)

    def is_word_guessed(self):
        return self.correct_letters.issubset(self.guessed_letters)

    def update_attempts(self, guess):
        if guess not in self.word:
            self.remaining_attempts -= 1


class InputHandler:
   

    @staticmethod
    def get_valid_input(guessed_letters):
        while True:
            guess = input("Enter a letter: ").lower()

            if len(guess) != 1 or not guess.isalpha():
                print("❌ Please enter a single alphabetic character.")
            elif guess in guessed_letters:
                print("⚠️ You have already guessed that letter.")
            else:
                return guess


class HangmanGame:
    

    def __init__(self):
        selector = WordSelector()
        word = selector.get_word()
        #print(word)
        self.game_state = GameState(word)

    def display_progress(self):
        displayed_word = [
            letter if letter in self.game_state.guessed_letters else "_"
            for letter in self.game_state.word
        ]
        print("\nWord:", " ".join(displayed_word))
        print("Guessed Letters:", " ".join(sorted(self.game_state.guessed_letters)))
        print("Remaining Attempts:", self.game_state.remaining_attempts)

    def play(self):
        print("🎯 Welcome to Hangman!")
        print("Guess the word, one letter at a time.")

        while self.game_state.remaining_attempts > 0:
            self.display_progress()

            guess = InputHandler.get_valid_input(
                self.game_state.guessed_letters
            )
            self.game_state.guessed_letters.add(guess)
            self.game_state.update_attempts(guess)

            if self.game_state.is_word_guessed():
                print("\n🎉 Congratulations! You guessed the word:", self.game_state.word)
                return

        print("\n💀 Game Over! The word was:", self.game_state.word)

if __name__ == "__main__":
    game = HangmanGame()
    game.play()
