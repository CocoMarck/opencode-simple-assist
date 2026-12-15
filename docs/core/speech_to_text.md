# `core/speech_to_text.py`

## Responsabilidad
Fachada de STT sobre Vosk + micrófono. Ofrece tres formas de capturar audio y devolver texto.

## API pública

### `SpeechToText`
- `__init__(vosk_manager: VoskManager, microphone_recorder: MicrophoneRecorder)`
  - Crea internamente un `CommandCapturer` con defaults (`silence_ms=1000`, `max_duration_s=60`).
  - `_rms_threshold` se define pero no se usa.

- `start_recording()`
  - Inicia grabación con buffer (`MicrophoneRecorder.start()`).

- `stop_recording() -> str`
  - Detiene grabación, toma buffer completo, lo pasa a un `KaldiRecognizer` nuevo y devuelve `text` del `FinalResult()`.

- `sync_recording_with_seconds(seconds: float) -> str`
  - Graba de forma bloqueante `seconds` (`sounddevice.rec` vía `MicrophoneRecorder`).
  - Reconoce y devuelve texto final.

- `speech_to_text_until_silence() -> str`
  - Delega a `CommandCapturer.capture()`.

## Dependencias
- Internas: `VoskManager`, `MicrophoneRecorder`, `CommandCapturer`.
- Externas: `vosk` (tipos importados), `json`.
- stdlib: `math`, `struct`, `time` (importados, no usados).

## Uso típico
```python
text = stt.speech_to_text_until_silence()
# o
stt.start_recording(); ...; text = stt.stop_recording()
```

## Limitaciones / notas
- `stop_recording()`/`sync_recording_with_seconds()` crean recognizer por llamada (simple, sin estado compartido).
- No expone configuración de `CommandCapturer` (silence/min_speech/max/rms threshold).
- `start_recording()` usa buffer interno del recorder; no debe mezclarse con `start_with_callback()` sin cuidar el estado.
- Sin manejo explícito de errores de audio/modelo; propaga excepciones.