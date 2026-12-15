# `core/voice_listener.py`

## Responsabilidad
Escuchar audio de forma continua, detectar una palabra clave con gramática restringida de Vosk y disparar callback cuando aparece.

## API pública

### `VoiceListener`
- `__init__(microphone_recorder, vosk_manager, keyword: str, on_command: Callable[[str], None], command_timeout: float = 8.0)`
  - `keyword` debe venir normalizada (`lower().strip()` según contrato del módulo).
  - `on_command(text)`: callback al detectar keyword/comando.

- `normalized_keyword` (property): `keyword.lower().strip()`.
- `start()`: inicia hilo worker + stream de micrófono con callback.
- `stop()`: señala stop, detiene mic y hace `join(timeout=2)`.

## Diseño interno
- Estado: `_State.WAITING_KEYWORD` / `_State.CAPTURING_COMMAND` (enum).
- Cola `_queue` (`maxsize=200`) para desacoplar callback de audio del procesamiento.
- `_on_audio`: encola `indata.tobytes()`; si la cola está llena, descarta bloque.
- `_run()` (hilo daemon):
  - En `WAITING_KEYWORD` usa recognizer con gramática `[keyword, "[unk]"]`.
  - Si detecta keyword en resultado parcial/final, pasa a `CAPTURING_COMMAND`.
  - En `CAPTURING_COMMAND` espera texto final; al recibirlo llama `_dispatch(text)`.
  - Si vence `command_timeout`, toma `FinalResult()` y despacha si hay texto.
- `_dispatch()` captura excepciones del callback y las imprime.

## Dependencias
- Internas: `core.vosk_manager.VoskManager`, `core.microphone_recorder.MicrophoneRecorder`.
- stdlib: `json`, `queue`, `threading`, `time`, `enum`, `typing`.

## Contratos importantes
- No llamar `stop()` desde dentro de `on_command` (puede intentar `join` del mismo hilo).
- El callback recibe texto capturado; puede ser imperfecto/no vacío solo por haber detectado keyword.

## Limitaciones / notas
- En la integración actual (`SimpleVoiceAssist`) el texto recibido en `on_command` se ignora; se usa solo como señal.
- `CAPTURING_COMMAND` depende de timeout/final result; no usa detección de silencio por RMS (eso lo hace `CommandCapturer`).
- Si `on_command` es `None`, `_dispatch` fallará al llamarlo.
- No hay reinicio automático ante errores del stream/hilo.