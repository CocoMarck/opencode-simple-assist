# `core/command_capturer.py`

## Responsabilidad
Capturar un comando de voz hasta detectar silencio, usando energía RMS para corte y Vosk para transcripción.

## API pública

### `CommandCapturer`
- `__init__(vosk_manager, microphone_recorder, silence_ms=800, min_speech_ms=250, max_duration_s=10, rms_threshold=300)`
  - `silence_ms`: silencio máximo desde la última voz detectada.
  - `min_speech_ms`: mínimo de habla antes de permitir corte por silencio.
  - `max_duration_s`: límite duro de seguridad (`<= 0` desactiva el corte por duración máxima).
  - `rms_threshold`: umbral RMS (int16) para considerar voz.

- `capture() -> str` (bloqueante)
  - Inicia recognizer Vosk fresco.
  - Arranca micrófono con callback.
  - Espera hasta silencio válido o máximo.
  - Detiene audio y devuelve `FinalResult().text`.

## Flujo interno
1. `_on_audio()` calcula RMS del bloque (`_rms()`).
2. Si `rms > rms_threshold`, marca `_speaking` y actualiza `_last_speech`.
3. Siempre alimenta a Vosk con `AcceptWaveform(data)`.
4. El bucle de `capture()`:
   - corta por `max_duration_s` (si aplica),
   - exige `min_speech_ms` desde primer voz,
   - corta cuando el silencio acumulado supera `silence_ms`.
5. En `finally`: limpia callback externo, espera 10 ms, detiene mic, obtiene resultado final y resetea estado.

## Dependencias
- Internas: `VoskManager`, `MicrophoneRecorder`.
- stdlib: `json`, `time`, `struct`, `math`.

## Uso
```python
capturer = CommandCapturer(vosk_manager, mic, silence_ms=1000, max_duration_s=60)
text = capturer.capture()
```

## Limitaciones / notas
- Es bloqueante (busy-wait con `sleep(0.01)`).
- No es thread-safe: usa estado mutable compartido (`_recognizer`, flags, timestamps).
- El umbral RMS es fijo; no hay calibración automática de ruido ambiente.
- `capture()` no devuelve parciales; solo resultado final.
- Importa `Optional` sin usar.
- Changelog marca pendiente: versión async + wrapper sync en `SpeechToText`.