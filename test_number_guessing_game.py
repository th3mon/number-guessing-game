import builtins
import number_guessing_game as game


def test_get_number_to_guess_from_user_valid(monkeypatch):
    inputs = iter(["1", "10"])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))
    monkeypatch.setattr(game.random, "randint", lambda a, b: 7)

    assert game.get_number_to_guess_from_user() == (7, 1, 10)


def test_get_number_to_guess_from_user_retries_on_invalid(monkeypatch, capsys):
    # invalid input = abc, then valid min/max
    inputs = iter(["abc", "2", "8"])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))
    monkeypatch.setattr(game.random, "randint", lambda a, b: 6)

    result = game.get_number_to_guess_from_user()
    out = capsys.readouterr().out

    assert game.MESSAGES["invalid"] in out
    assert result == (6, 2, 8)


def test_get_number_to_guess_choice_y(monkeypatch):
    # range? y, min/max 3/9
    inputs = iter(["y", "3", "9"])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))
    monkeypatch.setattr(game.random, "randint", lambda a, b: 4)

    assert game.get_number_to_guess() == (4, 3, 9)


def test_get_number_to_guess_choice_n_default(monkeypatch):
    inputs = iter(["n"])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))
    monkeypatch.setattr(game.random, "randint", lambda a, b: 77)

    assert game.get_number_to_guess() == (77, 1, 100)


def test_get_number_to_guess_invalid_choice_then_valid(monkeypatch, capsys):
    inputs = iter(["x", "N"])  # x -> invalid_choice, N -> lower() => n
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))
    monkeypatch.setattr(game.random, "randint", lambda a, b: 12)

    result = game.get_number_to_guess()
    out = capsys.readouterr().out

    assert game.MESSAGES["invalid_choice"] in out
    assert result == (12, 1, 100)


def test_game_congratulations_on_first_try(monkeypatch, capsys):
    # range? n, then we guess correctly on the first try
    inputs = iter(["n", "50"])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))
    monkeypatch.setattr(game.random, "randint", lambda a, b: 50)

    game.game()
    out = capsys.readouterr().out

    assert game.MESSAGES["welcome"] in out
    assert game.MESSAGES["congratulations"] in out


def test_game_game_over_after_5_attempts(monkeypatch, capsys):
    # range? n, then we guess too low five times
    inputs = iter(["n", "1", "1", "1", "1", "1"])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))
    monkeypatch.setattr(game.random, "randint", lambda a, b: 50)

    game.game()
    out = capsys.readouterr().out

    assert game.MESSAGES["low"] in out
    assert "Game over!" in out
    assert "The number was 50" in out
