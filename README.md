# Lyrish

Reproductor de música para la terminal que muestra la letra sincronizada en tiempo real.

## Instalación

```bash
pip install -r requirements.txt   # instala Lyrish en modo editable + pytest
```

## Uso

```bash
lyrish            # o, sin instalar: python -m lyrish
```

Pega la ruta de una canción o escribe `/ayuda` para ver los comandos.

- `/carpeta C:\Users\tu\Music` guarda una carpeta; Lyrish encuentra las canciones de sus subcarpetas.
  `/carpeta` lista las carpetas guardadas y `/quitar 2` quita la segunda (sin número, pregunta cuál).
- `/menu` lista tu biblioteca (las recientes primero, marcadas con ↺); `/menu búsqueda` filtra.
  Escribe el número de la canción para reproducirla.

## Crear el ejecutable

```powershell
.\build.ps1
```

Genera `dist\Lyrish.exe`: un solo archivo que funciona con doble clic en cualquier
Windows, sin instalar Python. Hay que volver a ejecutar `build.ps1` después de cada
cambio en el código. Si PowerShell bloquea el script:
`powershell -ExecutionPolicy Bypass -File .\build.ps1`.

## Arquitectura

Estilo NestJS: cada funcionalidad es un **módulo** en `modules/`, la terminal es la
capa de presentación en `cli/` y `app.py` conecta todo (como el `AppModule`).

```
lyrish/
├── app.py                     # Crea las piezas y las conecta
├── modules/                   # Funcionalidades
│   ├── playback/              #   Reproducir audio
│   │   ├── audio_formats.py   #     Formatos soportados
│   │   ├── interfaces.py      #     Contrato Player
│   │   ├── playback_clock.py  #     Tiempo transcurrido sin pausas
│   │   └── adapters/          #     Implementaciones (pygame)
│   ├── songs/                 #   Canciones y sus etiquetas
│   │   ├── models.py          #     Song
│   │   ├── interfaces.py      #     Contrato SongReader
│   │   ├── tag_fields.py      #     Campos de texto en ID3, Vorbis o MP4
│   │   └── adapters/          #     Lector con mutagen
│   ├── library/               #   Biblioteca: carpetas, canciones e historial
│   │   ├── service.py         #     Guarda y busca
│   │   ├── song_search.py     #     Búsqueda sin mayúsculas ni tildes
│   │   └── adapters/          #     library.json y recorrido de carpetas
│   ├── settings/              #   Configuración (tema elegido)
│   ├── storage/               #   Documentos JSON en la carpeta de datos
│   └── lyrics/                #   Letras
│       ├── models.py          #     LyricLine, LyricPosition
│       ├── interfaces.py      #     Contratos LyricsSource, LyricsStore, JsonHttpClient
│       ├── service.py         #     Prueba las fuentes en orden
│       ├── lrc_parser.py      #     Formato .lrc (leer y escribir)
│       ├── lyric_timeline.py  #     Qué línea suena en cada momento
│       ├── lrclib_search.py   #     Qué preguntar a LRCLIB y qué resultado elegir
│       └── adapters/          #     Fuentes: .lrc local, incrustada, biblioteca, LRCLIB
└── cli/                       # Terminal interactiva
    ├── shell.py               #   Bucle del prompt
    ├── dispatcher.py          #   Comando o canción
    ├── song_player.py         #   Reproduce con la letra en vivo
    ├── commands/              #   Un archivo por comando (/ayuda, /tema, ...)
    ├── views/                 #   Lo que se dibuja
    └── themes/                #   Paletas de color
```

Cada módulo usa los mismos nombres de archivo: `models.py`, `interfaces.py`,
`service.py` y `adapters/`. Las reglas completas están en `AGENTS.md`.

**Regla:** `cli/` puede usar `modules/`, pero ningún módulo usa `cli/`.
Así la lógica (reproducir, buscar letras) no depende de la terminal.

Los datos del usuario viven en `%APPDATA%\Lyrish`: `library.json` (carpetas,
canciones e historial), `settings.json` (tema elegido) y `lyrics\` (letras encontradas en LRCLIB, para usarlas
sin internet la próxima vez).

## Pruebas

```bash
pytest
```
