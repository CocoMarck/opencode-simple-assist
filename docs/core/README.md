# Documentación de `core/`

Índice de la documentación técnica de los módulos en `core/`. Cada archivo describe la responsabilidad, API, dependencias y limitaciones observadas del código actual.

## Mapa rápido

| Módulo | Rol | Nivel |
|---|---|---|
| [`paths.py`](./paths.md) | Resolución de rutas del proyecto y del workdir | Base |
| [`config_manager.py`](./config_manager.md) | Carga de `simple_assist.toml` a `AssistConfig` | Base |
| [`app_factory.py`](./app_factory.md) | Composition root: construye dependencias y `AppContext` | Núcleo |
| [`workdir_manager.py`](./workdir_manager.md) | Prepara el sandbox/workdir del asistente | Núcleo |
| [`agent_manager.py`](./agent_manager.md) | Renderiza `AGENTS.md` desde plantilla Jinja | Base |
| [`open_code_manager.py`](./open_code_manager.md) | Wrapper de CLI `opencode` (modelos/sesiones/run) | Núcleo |
| [`simple_assist.py`](./simple_assist.md) | Orquesta prompt → OpenCode → TTS | Núcleo |
| [`simple_voice_assist.py`](./simple_voice_assist.md) | Loop por voz: keyword → STT → request | Núcleo |
| [`voice_listener.py`](./voice_listener.md) | Escucha continua y detecta palabra clave | Núcleo |
| [`speech_to_text.py`](./speech_to_text.md) | Fachada STT (grabación fija / hasta silencio) | Núcleo |
| [`command_capturer.py`](./command_capturer.md) | Captura comando por audio hasta silencio (RMS + Vosk) | Núcleo |
| [`microphone_recorder.py`](./microphone_recorder.md) | Entrada de micrófono con `sounddevice` | Base |
| [`vosk_manager.py`](./vosk_manager.md) | Crea `KaldiRecognizer` (con gramática opcional) | Base |
| [`espeak_manager.py`](./espeak_manager.md) | Salida TTS con `espeak-ng` | Base |

## Flujo general

```text
main.py
  -> AppPaths.defaults()
  -> ConfigManager(...).load()          => AssistConfig
  -> AppFactory(config, paths).build()  => AppContext
      -> WorkdirManager.ensure()        (crea workdir, AGENTS.md, copia config)
      -> MicrophoneRecorder + VoskManager + VoiceListener + SpeechToText
      -> OpenCodeManager + EspeakManager + SimpleAssist + SimpleVoiceAssist

Modo voz (default): context.simple_voice_assist.loop()
  VoiceListener detecta keyword
    -> SimpleVoiceAssist._on_keyword() (marca flag)
    -> loop detiene listener, habla "talk"
    -> SpeechToText.speech_to_text_until_silence()
    -> SimpleAssist.request(texto)
         -> selecciona/crea sesión por fecha (memoria en días)
         -> OpenCodeManager.run_by_id/run_by_title(..., agent="plan")
         -> markdown.normalize(stdout)
         -> EspeakManager.speak(texto_normalizado)

Modo GUI (--gui): MainWindow(ui, simple_assist, stt)
  botón enviar -> SimpleAssist.request(texto)
  botón speech -> STT en hilo (QThread) -> inserta texto en input
```

## Dependencias externas relevantes

- `vosk` + modelo local en `models/` (STT).
- `sounddevice`/PortAudio (micrófono).
- `espeak-ng` (TTS, comando del sistema).
- `opencode` CLI (ejecución del agente/modelo).
- `jinja2` (plantilla `AGENTS.md`).
- `PyQt6` (GUI opcional).

## Convenciones observadas

- El workdir por defecto es `~/.local/share/simple_assist` (ver `paths.py`).
- Las sesiones de OpenCode se nombran `assist-YYYY-MM-DD`.
- `SimpleAssist` usa `agent="plan"` al ejecutar `opencode run`.
- La normalización de Markdown para TTS vive en `tts/markdown.py` (fuera de `core/`).
