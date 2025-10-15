from __future__ import annotations
import os
import random
import shutil
import sys
import time
from typing import Dict, List, Optional, Tuple

# /C:/Users/Administrator/Documents/DEV/Coffe_Chatbot/main.py
"""
CLI Coffee Shop chatbot (user-friendly, tidy, and slightly fancy).

Highlights:
- Cross-platform clear screen.
- Consistent input handling with validation and helpful prompts.
- Non-recursive re-prompting (no stack growth).
- Friendly greeting, random phrases, order summary and confirmation.
- Optional ANSI colors (auto-disabled if not supported).
- Type hints and docstrings for readability.

Run:
  python main.py
Exit any time:
  Type 'q' or 'quit' at a prompt.
"""


# ---------- Config ----------
PAUSE_SHORT = 1.2
PAUSE_MED = 1.8

def _supports_color() -> bool:
    # Basic heuristic for ANSI color support
    if os.name != "nt":
        return sys.stdout.isatty()
    return bool(
        os.environ.get("WT_SESSION")  # Windows Terminal
        or os.environ.get("ANSICON")  # ConEmu/AnsiCon
        or os.environ.get("TERM") in {"xterm", "xterm-256color"}
    )

ENABLE_COLOR = _supports_color()

# ANSI color helpers (safe no-op if not supported)
def color(text: str, code: str) -> str:
    if not ENABLE_COLOR:
        return text
    return f"{code}{text}\033[0m"

C = {
    "title": "\033[96m",    # cyan
    "ok": "\033[92m",       # green
    "warn": "\033[93m",     # yellow
    "err": "\033[91m",      # red
    "bold": "\033[1m",
}


# ---------- Utilities ----------
def clean() -> None:
    """Clear the console (cross-platform)."""
    os.system("cls" if os.name == "nt" else "clear")


def pause(seconds: float = PAUSE_SHORT) -> None:
    """Small UX pause to make the flow friendlier."""
    time.sleep(seconds)


def hr(char: str = "─") -> None:
    """Horizontal rule, width-aware."""
    width = shutil.get_terminal_size((70, 20)).columns
    print(char * max(20, min(width, 100)))


def header(title: str) -> None:
    """Pretty section header."""
    clean()
    hr()
    print(color(title.center(40), C["title"]))
    hr()


def friendly_ack(options: List[str]) -> str:
    """Pick a friendly randomized acknowledgment."""
    pool = [
        "Excellent choice!",
        "Great pick!",
        "Nice taste!",
        "Coming right up!",
        "Love that one!",
    ]
    return random.choice(pool)


# ---------- Input handling ----------
Choice = Tuple[str, str, List[str]]  # (key, label, aliases)

def ask_choice(question: str, choices: List[Choice], allow_quit: bool = True) -> Optional[Tuple[str, str]]:
    """
    Display a multiple-choice question and return (key, label).
    - choices: [("a", "Small", ["s", "small"]), ...]
    - returns None if user quits.
    """
    key_to_label: Dict[str, str] = {k: lbl for k, lbl, _ in choices}
    all_aliases: Dict[str, str] = {}
    for k, lbl, aliases in choices:
        for a in [k, lbl, *aliases]:
            all_aliases[a.lower()] = k

    while True:
        print(question)
        for k, lbl, _ in choices:
            print(f"  [{color(k, C['bold'])}] {lbl}")
        if allow_quit:
            print(f"  [{color('q', C['bold'])}] Quit")
        raw = input("> ").strip()
        norm = raw.lower()

        if allow_quit and norm in {"q", "quit", "exit"}:
            return None

        # Accept key, label, or alias
        key = all_aliases.get(norm)
        if key and key in key_to_label:
            label = key_to_label[key]
            print(color(f"{friendly_ack([label])} You chose: {label}", C["ok"]))
            pause()
            return key, label

        print(color("Invalid option. Please choose from the list.", C["warn"]))
        pause(1.0)
        clean()


# ---------- Order flow ----------
def welcome_coffee() -> None:
    header("Welcome to the AI Coffee Shop ☕")
    name = input("How should we call you? ").strip() or "Guest"
    print(f"Nice to meet you, {color(name, C['bold'])}! Let's brew something special.")
    pause(PAUSE_MED)

    header("Choose a size")
    size = ask_choice(
        "What size drink can I get for you?",
        [
            ("a", "Small", ["s", "small"]),
            ("b", "Medium", ["m", "medium"]),
            ("c", "Large", ["l", "large"]),
        ],
    )
    if size is None:
        goodbye()
        return
    _, size_label = size

    header("Pick a drink")
    drink = ask_choice(
        "What kind of drink would you like?",
        [
            ("a", "Brewed Coffee ☕", ["brewed", "coffee", "brewed coffee"]),
            ("b", "Mocha 🧉", ["mocha"]),
            ("c", "Latte 🍵", ["latte"]),
        ],
    )
    if drink is None:
        goodbye()
        return
    drink_key, drink_label = drink

    milk_label = None
    if drink_key == "c":  # Latte: ask milk type
        header("Choose your milk")
        milk = ask_choice(
            "What kind of milk for your latte?",
            [
                ("a", "2% Milk", ["2", "2%", "whole", "two percent"]),
                ("b", "Non-fat Milk", ["skim", "nonfat", "non-fat"]),
                ("c", "Soy Milk", ["soy"]),
            ],
        )
        if milk is None:
            goodbye()
            return
        _, milk_label = milk

    # Summary and confirm
    header("Confirm your order")
    lines = [
        f"Size:  {color(size_label, C['bold'])}",
        f"Drink: {color(drink_label, C['bold'])}",
    ]
    if milk_label:
        lines.append(f"Milk:  {color(milk_label, C['bold'])}")
    print("\n".join(lines))
    print()
    confirm = ask_choice(
        "Does everything look good?",
        [
            ("y", "Yes, place the order", ["yes", "y"]),
            ("n", "No, cancel", ["no", "n"]),
        ],
    )
    if confirm is None or confirm[0] == "n":
        print(color("Order canceled. No worries—come back anytime!", C["warn"]))
        pause(PAUSE_SHORT)
        goodbye()
        return

    order_id = random.randint(1000, 9999)
    print(color(f"Awesome! Your order #{order_id} is being prepared...", C["ok"]))
    pause(PAUSE_MED)
    print("Thanks for choosing our little shop. Have a wonderful day!")
    pause(PAUSE_SHORT)


def goodbye() -> None:
    print(color("Goodbye! 👋", C["ok"]))
    pause(0.8)


if __name__ == "__main__":
    welcome_coffee()