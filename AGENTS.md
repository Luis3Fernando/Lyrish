# AGENTS.md

Rules for any agent working on this repository.

## About the project

Lyrish is a music player that lives in the terminal. The user opens it in a small window (to the side of the screen or minimized), gives it a song, and watches the lyrics appear line by line, in sync with the music.

The goal: **any local song plays, and its lyrics show up in real time.**

### How it works

1. The user types commands in an interactive prompt (`lyrish ❯`) or pastes the path to an audio file.
2. Lyrish plays the file and shows the current lyric line, the previous and next lines, and a progress bar.
3. Lyrics are looked up in this order, stopping at the first match:
   1. A `.lrc` file next to the audio file, with the same name.
   2. Lyrics embedded in the audio file's tags.
   3. Lyrish's own lyrics library (lyrics found before).
   4. The internet (LRCLIB), searched by the artist, title and duration from the file's tags, or by the filename. A lyric found online is saved to the library, so it works offline next time.
   5. If nothing is found, the song plays anyway and says the lyrics are not available.
4. `Ctrl+C` cancels the current song and returns to the prompt without closing the app.

### Features

- Interactive prompt in Spanish or English, with commands, autocomplete and color themes (neon, minimal, retro, matrix, sunset, ocean, sakura, vaporwave, forest, ice).
- Saved music folders: the user adds a folder and Lyrish finds every song in it and its subfolders. Songs added by path are saved too.
- History of played songs, and a menu to choose from the library with search.
- Lists (themes, languages, songs, folders to remove) are chosen with the arrow keys and Enter; Esc goes back.

### Out of scope (for now)

- YouTube or any streaming service.
- Playback queues: one song at a time.
- Generating lyrics with AI or speech recognition.

## Tech

- Python >= 3.10
- `rich` and `prompt_toolkit` for the terminal UI, `pygame` for playback, `numpy` to measure the song's volume, `mutagen` for audio tags
- Run: `python -m lyrish` (or `lyrish` after `pip install -r requirements.txt`)
- Test: `pytest`
- Build the standalone `dist\Lyrish.exe`: `.\build.ps1` (PyInstaller, from the `build` extra)

## Structure

The code follows a NestJS-style layout: features are **modules** under `lyrish/modules/`, the terminal is the presentation layer under `lyrish/cli/`, and `app.py` is the composition root (like `AppModule`).

```
lyrish/
├── app.py                     # Composition root: builds the pieces and wires them together
├── modules/                   # Features (domain + logic + adapters)
│   ├── playback/
│   │   ├── audio_formats.py   #   Supported audio formats
│   │   ├── interfaces.py      #   Player protocol
│   │   ├── playback_clock.py  #   Elapsed time without pauses
│   │   └── adapters/
│   │       └── pygame_player.py
│   ├── songs/
│   │   ├── models.py          #   Song: path, title, artist, duration, embedded lyrics
│   │   ├── interfaces.py      #   SongReader protocol
│   │   ├── tag_fields.py      #   Finds a text field in ID3, Vorbis or MP4 tags
│   │   └── adapters/
│   │       └── mutagen_song_reader.py
│   ├── library/
│   │   ├── models.py          #   LibraryState (folders, songs, history), LibraryEntry
│   │   ├── interfaces.py      #   LibraryStore, SongScanner protocols
│   │   ├── service.py         #   Saves folders and played songs, searches the library
│   │   ├── song_search.py     #   Word search ignoring case and accents
│   │   └── adapters/
│   │       ├── document_library_store.py # Library state as a JSON document
│   │       └── filesystem_song_scanner.py
│   ├── settings/
│   │   ├── models.py          #   Settings (chosen theme and language)
│   │   ├── interfaces.py      #   SettingsStore protocol
│   │   └── adapters/
│   │       └── document_settings_store.py
│   ├── visualizer/
│   │   ├── models.py          #   LoudnessProfile: energy of every 50 ms of the song
│   │   ├── interfaces.py      #   LoudnessReader protocol
│   │   ├── loudness_level.py  #   Volume level from 0 to 1 at a given time
│   │   └── adapters/
│   │       └── pygame_loudness_reader.py
│   ├── storage/
│   │   ├── interfaces.py      #   JsonDocument protocol
│   │   └── adapters/
│   │       └── json_file.py   #   JSON file in the user's config directory
│   └── lyrics/
│       ├── models.py          #   LyricLine, LyricPosition, LyricGap
│       ├── interfaces.py      #   LyricsSource, LyricsStore, JsonHttpClient protocols
│       ├── service.py         #   Tries the sources in order
│       ├── lrc_parser.py      #   LRC format (read and write)
│       ├── lyric_timeline.py  #   Which line is playing at a given time
│       ├── typing_reveal.py   #   How many letters of the current line are typed so far
│       ├── lyric_gap.py       #   Whether the lyrics are paused and how the countdown goes
│       ├── lyrics_file_name.py      #   File name of a song's lyrics in the library
│       ├── lrclib_search.py         #   What to ask LRCLIB and which result to keep
│       ├── saving_lyrics_source.py  #   Wraps a source and saves what it finds
│       └── adapters/
│           ├── lrc_file.py              # Reads a .lrc file from disk
│           ├── local_lrc_source.py
│           ├── embedded_lyrics_source.py
│           ├── file_lyrics_library.py   # Lyrics library in the user's config directory
│           ├── lrclib_source.py
│           └── urllib_json_client.py
└── cli/                       # Presentation layer: the interactive terminal
    ├── shell.py               #   Prompt loop
    ├── dispatcher.py          #   Routes input to a command or to a song
    ├── song_opener.py         #   Opens a song from a pasted path and remembers it
    ├── user_path.py           #   Turns a pasted path (with or without quotes) into a Path
    ├── number_choice.py       #   Picks an option from a numbered list by a typed number
    ├── arrow_picker.py        #   Chooses an option with the arrow keys (prompt_toolkit)
    ├── song_player.py         #   Plays a song with live lyrics until it ends or Ctrl+C
    ├── completer.py           #   Autocomplete
    ├── session.py             #   Session state
    ├── terminal.py            #   Prints views and messages with the active theme and language
    ├── commands/              #   One file per command, plus catalog and registry
    ├── views/                 #   Build what is drawn (renderables)
    ├── languages/             #   Interface texts: model, one file per language, catalog
    └── themes/                #   Color theme model and catalog
tests/                         # Mirrors lyrish/: tests/cli/, tests/modules/<module>/
└── fixtures/                  # Small sample files used by tests
```

### Module convention

Every module in `modules/` uses the same file names, so any module reads the same way. A module only has the files it needs.

| File | Holds | Nest equivalent |
|------|-------|-----------------|
| `models.py` | Frozen dataclasses of the domain. No I/O, no external libraries | `*.entity.ts` |
| `interfaces.py` | Small `typing.Protocol` contracts | `interfaces/` |
| `service.py` | Logic that coordinates the module's pieces through its interfaces | `*.service.ts` |
| `adapters/` | Concrete implementations of the interfaces (pygame, HTTP, files, tags). One class per file, named after the technology: `pygame_player.py`, `lrclib_source.py` | providers |
| `<topic>.py` | Pure logic with one job, named after what it does: `lrc_parser.py`, `audio_formats.py` | helpers |

- A new feature is a new folder in `modules/` (for example `modules/library/` for saved folders and history).
- Only `adapters/` may do I/O (disk, network, audio). Everything else in a module is pure and testable without them.

### CLI convention

| Folder / file | Holds | Nest equivalent |
|---------------|-------|-----------------|
| `commands/<name>_command.py` | One command: its handler and its `Command` constant (`THEME_COMMAND`) | controller |
| `commands/catalog.py` | The tuple of all commands. Adding a command is adding it here | module `controllers` |
| `views/<name>_view.py` | Functions `render_*` that return rich renderables, or `*_choices` that return the labels of a list chosen with the arrows. They never print | components |
| `views/layout.py` | Shared visual pieces: panel, indent, paddings | shared styles |
| `themes/catalog.py` | The tuple of all themes | config |
| `languages/<language>.py` | Every text the user sees, in one language (`Texts`) | i18n files |
| `languages/catalog.py` | The tuple of all languages | config |
| `terminal.py` | The only place that prints | renderer |

- Commands receive `(session, arguments)` and reach the terminal and the commands through `session`. No global state.
- A command that takes arguments declares `suggest_arguments`; the completer never names a specific command.

### Dependency rules

- `cli/` may import from `modules/`. Nothing in `modules/` imports from `cli/`.
- A module may import another module's `models.py` and `interfaces.py`, never its adapters.
- Concrete implementations (pygame, HTTP clients, file storage, the rich `Console`) are created only in `app.py` and passed in. Modules never build their own dependencies.

## Code rules

### Language

- Code is written in English: identifiers, files, folders, tests and commit messages.
- Every module starts with a single-line docstring **in Spanish** that says what the file does:

  ```python
  """Reglas sobre archivos de audio."""
  ```

- Text shown to the user (UI messages, command names such as `/ayuda`) never lives in code: it is a field of `Texts` in `cli/languages/models.py`, written in every language file (`spanish.py`, `english.py`). Views and commands read it from `session.terminal.texts`.
- A command's name, aliases, description and usage are a `CommandText` in each language. Every language's names work at any time; help and autocomplete show the active language's.

### No comments

- No `#` comments. No docstrings on functions, classes or methods. The module docstring above is the only exception.
- If code seems to need a comment, rename it or extract a well-named function instead.

### No repetition

- Never duplicate logic. When something is written twice, extract it.
- Lists that drive behavior (commands, themes, lyrics sources) live in one place, and everything else is derived from them.

### SOLID

- **Single responsibility:** each module, class and function has one reason to change.
- **Open/closed:** extend by adding, not by editing. A new command is a new entry in the registry; a new lyrics source is a new class.
- **Liskov substitution:** every implementation of a protocol can replace any other without the caller noticing.
- **Interface segregation:** keep `typing.Protocol` interfaces small and focused.
- **Dependency inversion:** features depend on protocols, not on concrete libraries. Concrete classes are wired in `app.py`.

### Readability

- Descriptive names, no abbreviations.
- Small functions that do one thing; prefer early returns over nested `if`.
- No magic values: use named constants.
- Type hints on public functions and methods.
- No dead code, unused imports or commented-out code.

## Data

- User data (saved folders, history, settings, lyrics cache) is stored in the user's config directory (`%APPDATA%\Lyrish` on Windows). It is never stored in the repository.
- No audio or media files in the repository. Tests use the small files in `tests/fixtures/`.

## Tests

- `pytest`. The `tests/` tree mirrors `lyrish/`, and each test file is named after the file it tests: `lyrish/modules/lyrics/lrc_parser.py` → `tests/modules/lyrics/test_lrc_parser.py`. Test file names are unique across the whole tree.
- Fakes that replace adapters (for example `FakePlayer`) live in `tests/fakes.py`.
- Shared fixtures live in `tests/conftest.py` (for example a `session` whose terminal output is captured). Fixture files are read with paths relative to the test file, never to the working directory.
- Adapters are replaced with fakes in tests (for example a fake clock); tests never touch audio, the network or the user's config directory.
- Pure logic (parsing, lyrics lookup order, library scanning) must be tested.
- Run `pytest` before proposing a commit. All tests must pass.

## Workflow

- When the user asks for an opinion or a design question, discuss options first. Write code only when the user asks for it.

## Git and commits

- **The agent never commits.** It also never runs `git add`, `git push`, `git merge`, `git rebase` or `git reset`. The developer runs those.
- The agent may only read the repository state (`git status`, `git diff`, `git log`) and switch or create branches when the developer asks for it.
- After every implementation, or any time code was changed, the agent ends its message with a single line: the proposed `git commit` command. It does not propose `git add`; the developer stages everything with `git add .`, so one commit covers all the changes.

  ```
  git commit -m "feat: add saved music folders"
  ```

- The message is in English and **all lowercase**.
- The type is one of:

  | Type       | Use for                                                         |
  |------------|-----------------------------------------------------------------|
  | `feat`     | A new feature for the user                                      |
  | `fix`      | A bug fix                                                       |
  | `refactor` | Restructuring or cleaning up code with no change in behavior    |
  | `test`     | Adding or changing tests and test fixtures                      |
  | `docs`     | Documentation: `README.md`, `AGENTS.md`, module docstrings      |
  | `style`    | Formatting or visual style, with no change in behavior          |
  | `build`    | Dependencies, packaging, config: `pyproject.toml`, `requirements.txt` |
