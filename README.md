# Lyrish

<div align="center">
  <kbd>
    <img src="./assets/logo.png" alt="Lyrish Logo" width="100"/>
  </kbd>
  <br />
  <br />

  ![Status](https://img.shields.io/badge/status-development-FF00FF)
  ![Platform](https://img.shields.io/badge/platform-Windows-FF00FF?logo=windows&logoColor=white)
  ![Python](https://img.shields.io/badge/Python-3.10+-FF00FF?logo=python&logoColor=white)
  ![Rich](https://img.shields.io/badge/Rich-15-FF00FF)
  ![pygame](https://img.shields.io/badge/pygame-2.6-FF00FF)
  ![Tests](https://img.shields.io/badge/tests-146_passing-FF00FF?logo=pytest&logoColor=white)

  **Lyrish** is a music player that lives in your terminal. Open it in a small window at the side of your screen, give it a song, and watch the lyrics appear line by line, in sync with the music. It finds the lyrics on its own: next to the file, inside its tags, in its own library or on the internet.

  <sub>🎵 Any local song · 🎤 Lyrics in real time · 🖥️ One double-click `.exe`</sub>
</div>

---

## 🖼️ Preview

<div align="center">
  <img src="./screenshots/banner.png" alt="Lyrish welcome screen" width="100%"/>
</div>

---

## 🚀 Features

- **Synced Lyrics:** The current line types itself letter by letter, at the pace of the song, under the previous line. The next line stays hidden, with a progress bar showing the elapsed and total time.
- **Music Without Lyrics:** During the intro and instrumental breaks the lyrics clear and an equalizer moves with the song's real volume: tall bars for a loud song, low and soft ones for a ballad. Three dots count down the last seconds before the lyrics come back.
- **Automatic Lyrics Lookup:** Lyrish tries four places in order and stops at the first match: a `.lrc` file next to the song, lyrics embedded in its tags, its own lyrics library and [LRCLIB](https://lrclib.net). If nothing is found, the song plays anyway.
- **Works Offline:** Every lyric found online is saved to the library as a readable `.lrc` file, so the next time it loads instantly without internet.
- **Reads Your Tags:** Title, artist and duration come from the file's tags. Lyrish plays MP3, WAV, OGG and FLAC. The duration is used to pick the right version of the lyrics.
- **Music Library:** Save your music folders and Lyrish finds every song in them and their subfolders. Songs opened by path and a history of recent plays are saved too.
- **Searchable Menu:** `/menu` lists your library with recent songs first. Type a few words to filter, ignoring case and accents, and pick a song with the arrow keys.
- **Color Themes:** Ten palettes (neon, minimal, retro, matrix, sunset, ocean, sakura, vaporwave, forest and ice). Pick one with the arrow keys and it is remembered for the next session.
- **Spanish or English:** `/idioma en` (or `/language es`) switches the whole interface, and the choice is remembered too.
- **Friendly Prompt:** Commands with aliases, autocomplete with `Tab`, suggestions when you mistype, and `Ctrl+C` stops the song without closing the app.
- **Standalone Executable:** One `build.ps1` creates `Lyrish.exe`, which runs with a double click on any Windows machine without installing Python.

---

## 🏗️ Project Structure

The project follows a **NestJS-style modular architecture**. Features are modules under `modules/`, the terminal is the presentation layer under `cli/`, and `app.py` is the composition root that builds the concrete pieces and wires them together:

```text
lyrish/
├── app.py          # Composition root: creates pygame, mutagen, HTTP and file adapters and connects them
├── modules/        # Features: models, protocols, pure logic and adapters
│   ├── playback/   # Audio playback (pygame) and a pause-aware clock
│   ├── songs/      # The Song model and tag reading (mutagen)
│   ├── lyrics/     # LRC format, line timeline, lookup order, local/embedded/library/LRCLIB sources
│   ├── library/    # Saved folders, played songs, history and search
│   ├── settings/   # User preferences (chosen theme and language)
│   ├── visualizer/ # How loud the song is at every moment, for the equalizer
│   └── storage/    # JSON documents in the user's data folder
└── cli/            # The interactive terminal
    ├── commands/   # One file per command, plus the catalog and registry
    ├── views/      # Functions that build what is drawn (they never print)
    ├── languages/  # Interface texts in Spanish and English
    └── themes/     # Color theme model and catalog
tests/              # Mirrors lyrish/, with fakes for every adapter
```

Only `adapters/` touch the disk, the network or the speakers. Everything else is pure and tested without them, and nothing in `modules/` imports from `cli/`. The full rules are in [`AGENTS.md`](./AGENTS.md).

---

## 🛠️ Technologies

| Area | Stack |
| --- | --- |
| **Language** | Python 3.10+ |
| **Terminal UI** | Rich 15 · prompt_toolkit 3 |
| **Audio** | pygame 2.6 (`pygame.mixer`) · numpy (volume of the equalizer) |
| **Tags** | mutagen 1.48 (ID3, Vorbis, MP4) |
| **Lyrics** | LRC format · [LRCLIB API](https://lrclib.net) through `urllib` |
| **Storage** | JSON and `.lrc` files in `%APPDATA%\Lyrish` |
| **Tests** | pytest |
| **Packaging** | PyInstaller + Pillow |

---

## ⚡ Technical Note: Keeping the Lyrics in Sync

> [!IMPORTANT]
> **The screen is redrawn ten times per second, and each frame only asks one question: which line is playing now?** The lyrics are sorted by time once, so finding the current line is a binary search. The playback clock subtracts the time spent paused, so the lyrics never drift ahead of the music.

```python
# lyrish/modules/lyrics/lyric_timeline.py
def locate_line(lines: Sequence[LyricLine], elapsed_seconds: float) -> LyricPosition:
    upcoming_index = bisect_right(lines, elapsed_seconds, key=_start_seconds)
    current_index = upcoming_index - 1
    return LyricPosition(
        previous=_line_at(lines, current_index - 1),
        current=_line_at(lines, current_index),
        upcoming=_line_at(lines, upcoming_index),
    )
```

> [!TIP]
> The lyrics lookup order is a single list in `app.py`. Adding a new source is adding one class that implements `LyricsSource.find(song)`, and wrapping a source in `SavingLyricsSource` makes everything it finds available offline.

```python
# lyrish/app.py
LyricsService([
    LocalLrcSource(),
    EmbeddedLyricsSource(),
    library,
    SavingLyricsSource(LrclibSource(UrllibJsonClient()), library),
])
```

---

## 📸 Screenshots

<div align="center">
  <table>
    <tr>
      <td align="center"><b>Now Playing · neon</b><br><sub>the line types itself</sub><br><img src="./screenshots/playing-neon.png" width="380"/></td>
      <td align="center"><b>Library Menu</b><br><sub>pick with ↑↓ and Enter</sub><br><img src="./screenshots/menu.png" width="380"/></td>
    </tr>
    <tr>
      <td align="center"><b>Instrumental Break · sunset</b><br><sub>the equalizer follows the volume</sub><br><img src="./screenshots/interlude-equalizer.png" width="380"/></td>
      <td align="center"><b>Countdown · ocean</b><br><sub>the lyrics are about to come back</sub><br><img src="./screenshots/interlude-countdown.png" width="380"/></td>
    </tr>
    <tr>
      <td align="center"><b>Now Playing · retro</b><br><img src="./screenshots/playing-retro.png" width="380"/></td>
      <td align="center"><b>Now Playing · matrix</b><br><img src="./screenshots/playing-matrix.png" width="380"/></td>
    </tr>
    <tr>
      <td align="center"><b>Now Playing · minimal · English</b><br><img src="./screenshots/playing-minimal.png" width="380"/></td>
      <td align="center"><b>Color Themes</b><br><img src="./screenshots/themes.png" width="380"/></td>
    </tr>
    <tr>
      <td align="center" colspan="2"><b>Language</b><br><img src="./screenshots/language.png" width="380"/></td>
    </tr>
    <tr>
      <td align="center" colspan="2"><b>Commands</b><br><img src="./screenshots/help.png" width="560"/></td>
    </tr>
  </table>
  <br />
  <sub>The captures are rendered from Lyrish's real views with a made-up demo song. More are in the <code>./screenshots/</code> folder.</sub>
</div>

---

## 🛠️ Installation

Follow these steps to run the project locally.

### ✅ Prerequisites

- [Python](https://www.python.org/downloads/) 3.10 or newer
- Windows (the build script and data folder assume it; the code itself is plain Python)

### 1️⃣ Clone the repository

```powershell
git clone https://github.com/Luis3Fernando/Lyrish.git
cd Lyrish
```

### 2️⃣ Create a virtual environment and install dependencies

```powershell
python -m venv env
.\env\Scripts\Activate.ps1
pip install -r requirements.txt
```

> [!NOTE]
> `requirements.txt` installs Lyrish in editable mode together with pytest, so code changes apply right away.

### 3️⃣ Start Lyrish

```powershell
lyrish
# or, without installing: python -m lyrish
```

Paste the path of a song, or type `/ayuda` to see the commands. Every command also has an English name (`/help`, `/folder`, `/theme`, `/language`…) that works in both languages:

| Command | What it does |
| --- | --- |
| `C:\Music\song.mp3` | Plays the song with its lyrics |
| `/menu [search]` | Lists your library (recent first): pick a song with ↑↓ and Enter |
| `/carpeta [path]` | Lists your music folders, or adds one |
| `/quitar [number]` | Removes a saved folder, chosen with ↑↓ or by its number |
| `/tema [name]` | Pick a color theme with ↑↓ and Enter, or switch straight to one |
| `/idioma [code]` | Pick the language with ↑↓ and Enter, or switch straight to one (`es`, `en`) |
| `/limpiar` · `/salir` | Clears the screen · closes Lyrish |

### 4️⃣ Run the tests

```powershell
pytest
```

### 5️⃣ Build the standalone `.exe`

```powershell
.\build.ps1
```

This creates `dist\Lyrish.exe` with the Lyrish logo as its icon. It runs with a double click on any Windows machine, without Python. Run `build.ps1` again after every code change.

### 6️⃣ Troubleshooting

- **PowerShell blocks the scripts:** run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, or use `powershell -ExecutionPolicy Bypass -File .\build.ps1`.
- **SmartScreen warns about `Lyrish.exe`:** this is common for unsigned executables. Choose *More info → Run anyway*.
- **VS Code says `rich` or `pygame` are not installed:** select `env\Scripts\python.exe` as the interpreter.
- **Your data:** the library (`library.json`), the theme (`settings.json`) and the saved lyrics (`lyrics\`) live in `%APPDATA%\Lyrish`. The `.exe` and `python -m lyrish` share them.

---

## 🎨 Adding a New Theme

Themes are fully data-driven. No command or view code needs to change:

1. Add a `ColorTheme` entry to `THEMES` in `lyrish/cli/themes/catalog.py`, with a name, a description in every language, a six-color gradient for the banner and the colors for text, accents, messages and borders.

`/tema` lists it with its color swatch, autocomplete suggests it, and the choice is remembered between sessions automatically. New commands work the same way: one file in `lyrish/cli/commands/` and one entry in `catalog.py`.

---

## 🚧 Project Status

<div align="center">
  <img src="https://img.shields.io/badge/status-in--development-FFD700?style=for-the-badge&logo=github" alt="Development Status" />
</div>

<br />

This project is in **active development**. Playback, synced lyrics, the four lyrics sources, the library and the themes are working and covered by tests. Next steps:

- [ ] Search the menu by tag title and artist, not only by file name.
- [ ] Pause, resume and seek with the keyboard while a song plays.
- [ ] Hide songs that were moved or deleted from the menu.
- [ ] Read synced lyrics stored in ID3 `SYLT` frames.

---

## 🤝 Credits

<div align="center">

Designed and developed by **Luis Chumbes**.

Synced lyrics provided by **[LRCLIB](https://lrclib.net)**, a free and open lyrics database.

</div>

<div align="center">
  <br />
  <sub>Made for singing along in the terminal 🎤</sub>
</div>
