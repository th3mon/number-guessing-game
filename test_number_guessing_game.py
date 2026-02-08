import number_guessing_game as game
from typing import Callable


InputFn = Callable[..., str]
OutputFn = Callable[[str], None]


def make_input(values: list[str]) -> InputFn:
    it = iter(values)

    def input_fn(*_args, **_kwargs) -> str:
        return next(it)

    return input_fn


def make_output_collector() -> tuple[list[str], OutputFn]:
    output: list[str] = []

    def output_fn(msg: str) -> None:
        output.append(msg)

    return output, output_fn


def test_get_number_to_guess_from_user_valid():
    input_fn = make_input(["1", "10"])
    output, output_fn = make_output_collector()

    number_to_guess, min_val, max_val = game.get_number_to_guess_from_user(
        input_fn=input_fn,
        output_fn=output_fn,
        randint_fn=lambda a, b: 7,
    )

    assert number_to_guess == 7
    assert min_val == 1
    assert max_val == 10
    assert output == []  # no errors printed


def test_get_number_to_guess_from_user_retries_on_invalid():
    # invalid input = abc, then valid min/max
    input_fn = make_input(["abc", "2", "8"])
    output, output_fn = make_output_collector()

    number_to_guess, min_val, max_val = game.get_number_to_guess_from_user(
        input_fn=input_fn,
        output_fn=output_fn,
        randint_fn=lambda a, b: 6,
    )

    assert game.MESSAGES["invalid"] in output
    assert number_to_guess == 6
    assert min_val == 2
    assert max_val == 8


def test_get_number_to_guess_choice_y():
    # range? y, min/max 3/9
    input_fn = make_input(["y", "3", "9"])
    output, output_fn = make_output_collector()

    number_to_guess, min_val, max_val = game.get_number_to_guess(
        input_fn=input_fn,
        output_fn=output_fn,
        randint_fn=lambda a, b: 4,
    )

    assert number_to_guess == 4
    assert min_val == 3
    assert max_val == 9
    assert game.MESSAGES["invalid_choice"] not in output


def test_get_number_to_guess_choice_n_default():
    input_fn = make_input(["n"])
    output, output_fn = make_output_collector()

    number_to_guess, min_val, max_val = game.get_number_to_guess(
        input_fn=input_fn,
        output_fn=output_fn,
        randint_fn=lambda a, b: 77,
    )

    assert number_to_guess == 77
    assert min_val == 1
    assert max_val == 100
    assert output == []


def test_get_number_to_guess_invalid_choice_then_valid():
    # x -> invalid_choice, N -> lower() => n
    input_fn = make_input(["x", "N"])
    output, output_fn = make_output_collector()

    number_to_guess, min_val, max_val = game.get_number_to_guess(
        input_fn=input_fn,
        output_fn=output_fn,
        randint_fn=lambda a, b: 12,
    )

    assert game.MESSAGES["invalid_choice"] in output
    assert number_to_guess == 12
    assert min_val == 1
    assert max_val == 100


def test_game_congratulations_on_first_try():
    # range? n, then we guess correctly on the first try
    input_fn = make_input(["n", "50"])
    output, output_fn = make_output_collector()

    game.game(
        input_fn=input_fn,
        output_fn=output_fn,
        randint_fn=lambda a, b: 50,
    )

    assert game.MESSAGES["welcome"] in output
    assert game.MESSAGES["congratulations"] in output


def test_game_game_over_after_5_attempts():
    # range? n, then we guess too low five times
    input_fn = make_input(["n", "1", "1", "1", "1", "1"])
    output, output_fn = make_output_collector()

    game.game(
        input_fn=input_fn,
        output_fn=output_fn,
        randint_fn=lambda a, b: 50,
    )

    assert game.MESSAGES["low"] in output
    assert any("Game over!" in line for line in output)
    assert any("The number was 50" in line for line in output)


def test_game_too_high_decrements_attempts_and_prints_message():
    # range? n, then we guess too high once, then correct
    input_fn = make_input(["n", "60", "50"])
    output, output_fn = make_output_collector()

    game.game(
        input_fn=input_fn,
        output_fn=output_fn,
        randint_fn=lambda a, b: 50,
    )

    assert game.MESSAGES["high"] in output
    assert "\nYou have 4 attempts left!" in output
    assert game.MESSAGES["congratulations"] in output


def test_game_non_number_guess_does_not_decrement_attempts():
    # range? n
    # guess: "abc" (invalid, attempts should NOT change)
    # guess: 1 (too low -> attempts goes from 5 to 4)
    # guess: 50 (correct)
    input_fn = make_input(["n", "abc", "1", "50"])
    output, output_fn = make_output_collector()

    game.game(
        input_fn=input_fn,
        output_fn=output_fn,
        randint_fn=lambda a, b: 50,
    )

    assert game.MESSAGES["invalid"] in output
    assert game.MESSAGES["low"] in output

    # Key assertion: after the first *valid* wrong guess, attempts should be 4 (so invalid input didn't decrement)
    assert "\nYou have 4 attempts left!" in output

    assert game.MESSAGES["congratulations"] in output
