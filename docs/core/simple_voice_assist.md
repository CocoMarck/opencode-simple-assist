# `core/simple_voice_assist.py`

## Responsabilidad
Extiende `SimpleAssist` para operación por voz en bucle: espera palabra clave, captura comando hablado y envía la petición al asistente.

## API pública

### `SimpleVoiceAssist(SimpleAssist)`
- `__init__(stt: SpeechToText, seconds: float, voice_listener: VoiceListener, *args, **kwargs)`
  - Pasa `*args/**kwargs` a `SimpleAssist` (`open_code_manager`, `espeak_manager`, `memory_in_days`, `model`).
  - Guarda STT y ventana `seconds` (usada como parámetro legacy/indicador).
  - Conecta `voice_listener.on_command = self._on_keyword`.
  - Estado interno: `_wait_keyword = True`.

- `request_by_keyword(text: str)`
  - Verifica keyword normalizada al inicio.
  - Remueve la primera coincidencia de keyword y llama `self.request(...)`.

- `request_by_stt()`
  - Captura audio por `stt.sync_recording_with_seconds(seconds)` y llama `request()`.

- `loop()`
  - Bucle principal bloqueante.

## Flujo de `loop()`
1. `voice_listener.start()`.
2. Mientras corre:
   - si `_wait_keyword` es `True`: espera (sleep 1s).
   - si se detectó keyword (`_on_keyword` pone flag en `False`):
     - detiene listener,
     - habla `"talk"` como indicador,
     - captura texto con `stt.speech_to_text_until_silence()`,
     - ejecuta `self.request(text)`,
     - reinicia listener y vuelve a esperar keyword.
3. `KeyboardInterrupt`: detiene listener y baja flag.

## Dependencias
- Internas: `SimpleAssist`, `SpeechToText`, `VoiceListener`.
- stdlib: `threading` (importado, no usado), `time`.

## Limitaciones / notas
- `_wait_keyword` se usa desde callback/hilo del listener y desde el loop sin lock (flag simple).
- `loop()` hace mucho (control + IO + negocio); el propio código lo señala como candidato a separar.
- `request_by_keyword()` asume que `text` tiene al menos una palabra.
- El texto capturado por `VoiceListener` se ignora (`on_keyword` solo marca evento); el comando real se toma después con STT hasta silencio.
- No hay manejo de errores por iteración (una excepción distinta de `KeyboardInterrupt` rompe el loop).
- `seconds` ya no se usa para la captura principal (se usa silencio), pero sigue en constructor/log.