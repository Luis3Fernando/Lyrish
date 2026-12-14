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

- Interactive prompt with commands, autocomplete and color themes (neon, minimal, retro, matrix).
- Saved music folders: the user adds a folder and Lyrish finds every song in it and its subfolders. Songs added by path are saved too.
- History of played songs, and a menu to choose from the library with search.

### Out of scope (for now)

- YouTube or any streaming service.
- Playback queues: one song at a time.
- Generating lyrics with AI or speech recognition.

## Tech

- Python >= 3.10
- `rich` and `prompt_toolkit` for the terminal UI, `pygame` for playback
- Run: `python -m lyrish` (or `lyrish` after `pip install -r requirements.txt`)
- Test: `pytest`

## Structure

The code is organized by feature. Each folder inside `lyrish/` is one part of the app.

```
lyrish/
├── app.py        # Composition root: builds the pieces and wires them together
├── playback/     # Audio playback
├── lyrics/       # Lyrics model, LRC format, lyrics sources
└── cli/          # Terminal UI: prompt, commands, autocomplete, themes
tests/
└── fixtures/     # Small sample files used by tests
```

- **Dependency rule:** `cli/` may import from any feature. No feature imports from `cli/`.
- A new feature gets its own folder (for example `library/` for saved folders and history).
- Concrete implementations (pygame, HTTP clients, file storage) are created in `app.py` and passed in. Features never build their own dependencies.

## Code rules

### Language

- Code is written in English: identifiers, files, folders, tests and commit messages.
- Every module starts with a single-line docstring **in Spanish** that says what the file does:

  ```python
  """Reglas sobre archivos de audio."""
  ```

- Text shown to the user (UI messages, command names such as `/ayuda`) is in Spanish.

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

- `pytest`, with tests in `tests/` named after the feature (`test_lrc.py`, `test_commands.py`).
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
