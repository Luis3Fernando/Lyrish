"""Tests de la elección por número en una lista."""
from io import StringIO

from lyrish.cli.number_choice import pick_by_number
from lyrish.cli.session import Session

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
