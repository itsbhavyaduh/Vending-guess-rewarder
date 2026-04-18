import tkinter as tk
import random

# Word list
words = ["python", "coding", "hangman", "developer", "computer"]

class VendingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Vending Machine Game")
        self.root.geometry("420x600")
        self.root.configure(bg="#1e1e1e")

        self.reset_game()

        # Title
        tk.Label(root, text="🎮 Vending Machine", font=("Arial", 16, "bold"),
                 bg="#1e1e1e", fg="white").pack(pady=10)

        # Word display
        self.word_label = tk.Label(root, font=("Arial", 24),
                                   bg="#1e1e1e", fg="#00ffcc")
        self.word_label.pack(pady=10)

        # Coin display
        self.coin_label = tk.Label(root, font=("Arial", 18),
                                   bg="#1e1e1e", fg="gold")
        self.coin_label.pack()

        # Machine window
        self.machine_display = tk.Label(root, text="🟦", font=("Arial", 40),
                                        bg="#333", width=4)
        self.machine_display.pack(pady=15)

        # Result text
        self.result = tk.Label(root, text="", font=("Arial", 12),
                               bg="#1e1e1e", fg="white")
        self.result.pack(pady=5)

        # Keyboard frame
        self.keyboard_frame = tk.Frame(root, bg="#1e1e1e")
        self.keyboard_frame.pack(pady=10)

        self.create_keyboard()

        # Restart button
        tk.Button(root, text="Restart", command=self.restart,
                  bg="orange").pack(pady=10)

        self.update_ui()

    def reset_game(self):
        self.word = random.choice(words)
        self.guessed = []
        self.coins = 0
        self.animating = False

        # 🔹 Pre-reveal some letters
        unique_letters = list(set(self.word))
        reveal_count = max(1, len(unique_letters) // 3)

        revealed = random.sample(unique_letters, reveal_count)
        self.guessed.extend(revealed)

    def get_display_word(self):
        return " ".join([l if l in self.guessed else "_" for l in self.word])

    def update_ui(self):
        self.word_label.config(text=self.get_display_word())
        self.coin_label.config(text="Coins: " + "💰" * self.coins)

    def create_keyboard(self):
        letters = "abcdefghijklmnopqrstuvwxyz"
        for i, letter in enumerate(letters):
            btn = tk.Button(self.keyboard_frame, text=letter.upper(), width=3,
                            command=lambda l=letter: self.handle_guess(l))
            btn.grid(row=i//9, column=i%9, padx=2, pady=2)

    def animate_coin(self):
        self.result.config(text="💰 Inserting coin...")
        self.root.after(300, lambda: self.result.config(text="✅ Correct!"))

    def animate_item(self):
        self.machine_display.config(text="⬜")
        self.root.after(300, lambda: self.machine_display.config(text="🎁"))

    def handle_guess(self, letter):
        if self.animating:
            return

        if letter in self.guessed:
            self.result.config(text="⚠️ Already guessed")
            return

        self.guessed.append(letter)

        if letter in self.word:
            self.coins += 1
            self.animate_coin()
        else:
            self.result.config(text="❌ Error! Wrong guess")

        self.update_ui()

        # Win condition
        if all(l in self.guessed for l in self.word):
            self.animating = True
            self.result.config(text="Processing...")
            self.root.after(800, self.animate_item)
            self.root.after(1500, lambda: self.result.config(text="🎉 Item Dispensed!"))

    def restart(self):
        self.reset_game()
        self.machine_display.config(text="🟦")
        self.result.config(text="")
        self.update_ui()


# Run the app
root = tk.Tk()
app = VendingGame(root)
root.mainloop()