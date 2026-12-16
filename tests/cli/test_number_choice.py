"""Tests de la elección por número en una lista."""
from io import StringIO

from lyrish.cli.number_choice import ask_for_choice, pick_by_number
from lyrish.cli.session import Session
from tests.fakes import ScriptedKeyboard

OPTIONS = ("uno", "dos", "tres")


def test_picks_the_option_with_that_number(session: Session) -> None:
    assert pick_by_number(session.terminal, OPTIONS, "3") == "tres"


def test_empty_answer_chooses_nothing_silently(session: Session, output: StringIO) -> None:
    assert pick_by_number(session.terminal, OPTIONS, "") is None
    assert output.getvalue() == ""


def test_out_of_range_or_text_warns(session: Session, output: StringIO) -> None:
    assert pick_by_number(session.terminal, OPTIONS, "0") is None
    assert pick_by_number(session.terminal, OPTIONS, "dos") is None
    assert output.getvalue().count("Elige un número del 1 al 3") == 2


def test_asks_and_uses_the_answer(session: Session, keyboard: ScriptedKeyboard) -> None:
    keyboard.answers.append("2")
    assert ask_for_choice(session.terminal, OPTIONS, "¿Cuál?") == "dos"
