# `core/simple_assist.py`

## Responsabilidad
Orquestar una petición de texto: seleccionar sesión de OpenCode por memoria de días, ejecutar el prompt y leer la respuesta con TTS.

## API pública

### `SimpleAssist`
- `__init__(open_code_manager: OpenCodeManager, espeak_manager: EspeakManager, memory_in_days: int, model: str)`

- `get_model() -> str`
  - Devuelve `self._model` si `OpenCodeManager.exist_model()` lo confirma.
  - Si no existe, devuelve `""` (deja que OpenCode use default).

- `request(text: str)`
  1. Calcula títulos de sesión candidatos (`assist-YYYY-MM-DD`) para los últimos `memory_in_days`.
  2. Busca desde el más antiguo al más reciente la última sesión existente.
  3. Si existe: `run_by_id(...)`; si no: `run_by_title(...)`.
  4. Normaliza salida (`strip`, manejo de timeout/error).
  5. Imprime resultado crudo.
  6. Habla `markdown.normalize(resultado)` con `EspeakManager`.

### Métodos internos
- `_normalize_datetime(value)`: `YYYY-MM-DD`.
- `_build_datetime_string(value)`: prefijo `assist-`.
- `_get_today_session_title()` (legacy, no usado).
- `_get_memory_session_titles() -> list[str]`.
- `_normalize_strip_result(func, *args, **kwargs) -> str`
  - Captura `subprocess.TimeoutExpired` → `"Timeout exception error."`
  - Captura `subprocess.CalledProcessError` → `"Bad call error. (...)"`

## Dependencias
- Internas: `tts.markdown.normalize`, `core.open_code_manager.OpenCodeManager`, `core.espeak_manager.EspeakManager`.
- stdlib: `datetime`, `subprocess`.

## Sesiones / memoria
- Título de sesión por día: `assist-YYYY-MM-DD`.
- `memory_in_days=4` busca hoy y los 3 días previos.
- Se elige la última sesión existente dentro de esa ventana (recorre de atrás hacia adelante).

## Limitaciones / notas
- Siempre ejecuta con `agent="plan"`.
- No hay validación de `text` vacío (igual ejecuta).
- El manejo de errores devuelve mensajes genéricos y los habla por TTS.
- `get_model()` consulta `opencode models` en cada petición (costo extra de proceso).
- No devuelve el texto de respuesta al caller; solo imprime/habla (efecto colateral).
- La selección de sesión depende del título (primera coincidencia en OpenCodeManager).