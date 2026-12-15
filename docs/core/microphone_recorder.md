# `core/microphone_recorder.py`

## Responsabilidad
Abstraer entrada de micrófono con `sounddevice` en modos de grabación fija, continua con buffer y continua con callback externo.

## API pública

### `MicrophoneRecorder`
- `__init__(sample_rate: int, blocksize: int = 8000, keep_buffer: bool = True)`
- `buffer` (property): `bytearray` interno.
- `get_duration_in_seconds(seconds: float) -> int`: frames = segundos * sample_rate.
- `start()`: inicia `InputStream` y acumula en buffer (si `keep_buffer`).
- `stop() -> bytearray`: detiene/cierra stream, limpia callback externo y retorna buffer.
- `sync_with_seconds(seconds: float) -> bytes`: graba bloqueante con `sounddevice.rec`.
- `start_with_callback(external_callback=None)`: inicia stream y reenvía bloques al callback externo.
- `clear_external_callback()`: quita callback externo.

## Callback de audio
`_callback(indata, frames, time, status)`:
- imprime `status` si existe,
- extiende buffer cuando `keep_buffer=True`,
- reenvía `(indata, frames, time, status)` al callback externo si está configurado.

## Dependencias
- Externa: `sounddevice`.

## Notas
- Formato fijo: mono (`channels=1`), `int16`.
- `start()` y `start_with_callback()` reemplazan el stream previo sin validar estado.
- `sync_with_seconds()` no usa `self._stream` ni `self._buffer`.
- Manejo de errores mínimo (imprime excepciones del callback externo).