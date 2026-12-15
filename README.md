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
│   └── lyrics/                #   Letras
│       ├── models.py          #     LyricLine
│       └── lrc_parser.py      #     Formato .lrc
└── cli/                       # Terminal interactiva
    ├── shell.py               #   Bucle del prompt
    ├── dispatcher.py          #   Comando o canción
    ├── commands/              #   Un archivo por comando (/ayuda, /tema, ...)
    ├── views/                 #   Lo que se dibuja
    └── themes/                #   Paletas de color
```

Cada módulo usa los mismos nombres de archivo: `models.py`, `interfaces.py`,
`service.py` y `adapters/`. Las reglas completas están en `AGENTS.md`.

**Regla:** `cli/` puede usar `modules/`, pero ningún módulo usa `cli/`.
Así la lógica (reproducir, buscar letras) no depende de la terminal.

Próximas piezas: fuentes de letras en `lyrics/` (archivo local, letra dentro
del mp3, biblioteca, LRCLIB) y `library/` (historial y configuración).

## Pruebas

```bash
pytest
```
