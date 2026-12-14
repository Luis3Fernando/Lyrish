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

Organizado por funcionalidad: cada carpeta es una parte de la app.

```
lyrish/
├── app.py            # Crea las piezas y las conecta
├── playback/         # Reproducir audio
│   ├── player.py     #   Reproductor (pygame)
│   └── formats.py    #   Formatos de audio soportados
├── lyrics/           # Letras
│   ├── models.py     #   LyricLine
│   └── lrc.py        #   Lectura del formato .lrc
└── cli/              # Interfaz de terminal
    ├── shell.py      #   Bucle del prompt
    ├── commands.py   #   Comandos (/ayuda, /tema, ...)
    ├── completer.py  #   Autocompletado
    ├── session.py    #   Estado de la sesión
    ├── ui.py         #   Todo lo que se dibuja
    └── themes.py     #   Paletas de color
```

**Regla:** `cli/` puede usar cualquier otra carpeta, pero ninguna carpeta usa `cli/`.
Así la lógica (reproducir, buscar letras) no depende de la terminal.

Próximas piezas: fuentes de letras en `lyrics/` (archivo local, letra dentro
del mp3, biblioteca, LRCLIB) y `library/` (historial y configuración).

## Pruebas

```bash
pytest
```
