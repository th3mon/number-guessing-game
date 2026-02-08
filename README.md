# Number Guessing Game

A simple command-line number guessing game written in Python.  
The player tries to guess a randomly generated number within a limited number of attempts.

## Features

- Custom number range or default range (1–100)
- Limited number of attempts
- Input validation
- Clear feedback: too high / too low
- Unit tests with pytest
- Code structured for easy testing (dependency injection)

---

## How the Game Works

1. The game asks if you want to define a custom range.
2. If yes, you enter the minimum and maximum numbers.
3. If no, the game uses the default range: **1–100**.
4. You have **5 attempts** to guess the number.
5. After each guess, the game tells you:
   - **Too high**
   - **Too low**
   - or **Congratulations** if correct.

If you run out of attempts, the game reveals the number.

---

## Requirements

- Python 3.9+
- pytest (for running tests)

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/number-guessing-game.git
cd number-guessing-game
```

## (Optional) Create a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
# or
.venv\Scripts\activate     # Windows
```

## Install test dependencies:

```bash
pip install pytest
```

## Running the Game

```bash
python number_guessing_game.py
```

## Running Tests

Run all tests:

```bash
pytest
```

## Watch mode (optional):

```bash
pip install pytest-watch
ptw
```

## Testing Approach

The code uses dependency injection for:

- input
- output
- random number generation

This allows tests to run without:

- monkeypatch
- capsys
- global state changes

Example:

```python
game.game(
    input_fn=my_input,
    output_fn=my_output,
    randint_fn=lambda a, b: 42,
)
```
