"""Tests de la lectura del formato LRC."""
from pathlib import Path

from lyrish.modules.lyrics.lrc_parser import decode_lrc, format_lrc, parse_lrc
from lyrish.modules.lyrics.models import LyricLine

FIXTURES = Path(__file__).parents[2] / "fixtures"


def test_reads_time_and_text() -> None:
    lines = parse_lrc("[00:12.50] Hola\n[01:02.00]  Mundo  \n")
    assert lines == [LyricLine(12.5, "Hola"), LyricLine(62.0, "Mundo")]


def test_ignores_metadata_and_blank_lines() -> None:
    lines = parse_lrc("[ar:Artista]\n[ti:Titulo]\n\n[00:01.00]Linea\n")
    assert lines == [LyricLine(1.0, "Linea")]


def test_sorts_by_time() -> None:
    lines = parse_lrc("[00:20.00]B\n[00:10.00]A\n")
    assert [line.text for line in lines] == ["A", "B"]


def test_line_with_several_timestamps_repeats_text() -> None:
    lines = parse_lrc("[00:10.00][00:30.00]Coro\n[00:20.00]Verso\n")
    assert lines == [LyricLine(10.0, "Coro"), LyricLine(20.0, "Verso"), LyricLine(30.0, "Coro")]


def test_accepts_one_digit_minutes_and_no_fraction() -> None:
    assert parse_lrc("[1:05]Uno\n") == [LyricLine(65.0, "Uno")]


def test_accepts_colon_before_fraction() -> None:
    assert parse_lrc("[00:05:50]Dos\n") == [LyricLine(5.5, "Dos")]


def test_ignores_malformed_timestamps() -> None:
    assert parse_lrc("[00:1.2.3]Rota\n[aa:bb]Rota\n") == []


def test_applies_offset_in_milliseconds() -> None:
    lines = parse_lrc("[offset:+500]\n[00:10.00]Antes\n[00:00.20]Inicio\n")
    assert lines == [LyricLine(0.0, "Inicio"), LyricLine(9.5, "Antes")]


def test_decode_removes_byte_order_mark() -> None:
    assert decode_lrc("﻿[00:01.00]Hola".encode("utf-8")) == "[00:01.00]Hola"


def test_decode_falls_back_to_windows_encoding() -> None:
    assert decode_lrc("[00:01.00]Canción".encode("cp1252")) == "[00:01.00]Canción"


def test_sample_fixture_is_sorted() -> None:
    lines = parse_lrc(decode_lrc((FIXTURES / "sample.lrc").read_bytes()))
    assert lines
    assert all(a.start_seconds <= b.start_seconds for a, b in zip(lines, lines[1:]))


def test_format_writes_minutes_seconds_and_centiseconds() -> None:
    assert format_lrc([LyricLine(65.5, "Uno"), LyricLine(0.0, "")]) == "[01:05.50]Uno\n[00:00.00]\n"


def test_format_then_parse_keeps_lines() -> None:
    lines = [LyricLine(1.25, "Hola"), LyricLine(62.0, "Mundo")]
    assert parse_lrc(format_lrc(lines)) == lines
