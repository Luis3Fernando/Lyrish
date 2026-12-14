from lyrish.lyrics.lrc import load_lrc, parse_lrc
from lyrish.lyrics.models import LyricLine


def test_parse_lrc_reads_time_and_text():
    lines = parse_lrc("[00:12.50] Hola\n[01:02.00]  Mundo  \n")
    assert lines == [LyricLine(12.5, "Hola"), LyricLine(62.0, "Mundo")]


def test_parse_lrc_ignores_metadata_and_blank_lines():
    lines = parse_lrc("[ar:Artista]\n[ti:Titulo]\n\n[00:01.00]Linea\n")
    assert lines == [LyricLine(1.0, "Linea")]


def test_parse_lrc_sorts_by_time():
    lines = parse_lrc("[00:20.00]B\n[00:10.00]A\n")
    assert [line.text for line in lines] == ["A", "B"]


def test_load_lrc_sample_file():
    lines = load_lrc("tests/fixtures/sample.lrc")
    assert lines
    assert all(a.time <= b.time for a, b in zip(lines, lines[1:]))
