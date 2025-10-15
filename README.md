# Coffee Shop (CLI)

A friendly terminal-based coffee shop chatbot. It guides you through choosing a size, drink, optional milk, and confirms your order.

- Cross-platform screen clearing and simple pauses for nicer UX
- Robust input handling with aliases and safe re-prompts
- Optional ANSI colors (auto-detected and disabled if unsupported)

Entry point: [main.py](main.py), main flow: [`welcome_coffee`](main.py)

## Requirements

- Python 3.8+

## Run

- Start the app:

```sh
python main.py
```

- Quit anytime by typing `q` or `quit`.

Optional: create and activate a virtual environment.

macOS/Linux:

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 main.py
```

Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python .\main.py
```

## Project Structure

```text
Coffe_Chatbot/
├─ main.py
├─ README.md
├─ pyproject.toml
├─ .python-version
└─ .gitignore
```

## Notes

- Colors: Automatically enabled when supported; otherwise plain text is used.
- On launch, you’ll be asked your name, then guided through size, drink, and milk (for lattes), followed by a clear summary and confirmation.
