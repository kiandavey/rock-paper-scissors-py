import random
import tkinter as tk
from tkinter import ttk

def get_computer_choice():
    return random.choice(["rock", "paper", "scissors"])


def determine_winner(player_choice, computer_choice):
    if player_choice == computer_choice:
        return "tie"

    winning_conditions = {
        "rock": "scissors",
        "paper": "rock",
        "scissors": "paper",
    }

    if winning_conditions[player_choice] == computer_choice:
        return "player"
    return "computer"


class RockPaperScissorsApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock Paper Scissors")
        self.root.resizable(False, False)

        self.player_score = 0
        self.computer_score = 0
        self.tie_score = 0
        self.round_number = 0

        main_frame = ttk.Frame(root, padding=20)
        main_frame.grid(row=0, column=0, sticky="nsew")

        title_label = ttk.Label(
            main_frame,
            text="Rock Paper Scissors",
            font=("Segoe UI", 18, "bold"),
        )
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 10))

        scoreboard_frame = ttk.LabelFrame(main_frame, text="Scoreboard", padding=10)
        scoreboard_frame.grid(row=1, column=0, columnspan=3, sticky="ew", pady=(0, 10))

        self.score_label = ttk.Label(
            scoreboard_frame,
            text=self.get_score_text(),
            font=("Segoe UI", 11),
            justify="left",
        )
        self.score_label.grid(row=0, column=0, sticky="w")

        self.result_label = ttk.Label(
            main_frame,
            text="Choose rock, paper, or scissors to start.",
            font=("Segoe UI", 11),
            wraplength=320,
            justify="center",
        )
        self.result_label.grid(row=2, column=0, columnspan=3, pady=(0, 15))

        self.create_choice_button(main_frame, "Rock", "rock", 3, 0)
        self.create_choice_button(main_frame, "Paper", "paper", 3, 1)
        self.create_choice_button(main_frame, "Scissors", "scissors", 3, 2)

        ttk.Button(main_frame, text="Reset Score", command=self.reset_game).grid(
            row=4, column=0, columnspan=1, pady=(15, 0), sticky="ew"
        )
        ttk.Button(main_frame, text="Exit", command=self.root.destroy).grid(
            row=4, column=2, columnspan=1, pady=(15, 0), sticky="ew"
        )

        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.columnconfigure(2, weight=1)

    def create_choice_button(self, parent, text, choice, row, column):
        ttk.Button(parent, text=text, command=lambda: self.play_round(choice)).grid(
            row=row,
            column=column,
            padx=5,
            sticky="ew",
        )

    def get_score_text(self):
        return (
            f"Rounds Played: {self.round_number}\n"
            f"Player Wins: {self.player_score}\n"
            f"Computer Wins: {self.computer_score}\n"
            f"Ties: {self.tie_score}"
        )

    def play_round(self, player_choice):
        self.round_number += 1
        computer_choice = get_computer_choice()
        winner = determine_winner(player_choice, computer_choice)

        if winner == "player":
            self.player_score += 1
            result_text = "You win this round!"
        elif winner == "computer":
            self.computer_score += 1
            result_text = "Computer wins this round!"
        else:
            self.tie_score += 1
            result_text = "It's a tie!"

        self.score_label.config(text=self.get_score_text())
        self.result_label.config(
            text=(
                f"Round {self.round_number}\n"
                f"You chose: {player_choice}\n"
                f"Computer chose: {computer_choice}\n"
                f"{result_text}"
            )
        )

    def reset_game(self):
        self.player_score = 0
        self.computer_score = 0
        self.tie_score = 0
        self.round_number = 0
        self.score_label.config(text=self.get_score_text())
        self.result_label.config(text="Scores reset. Choose rock, paper, or scissors to play again.")


def main():
    root = tk.Tk()
    RockPaperScissorsApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
