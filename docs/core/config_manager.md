# `core/config_manager.py`

## Responsabilidad
Leer `simple_assist.toml` y exponerlo como objeto tipado (`AssistConfig`) para el resto de la app.

## API pública

### `AssistConfig` (`@dataclass(frozen=True)`)
- `name: str` — nombre/palabra clave del asistente.
- `model: str` — modelo OpenCode solicitado.
- `memory_in_days: int` — días de memoria de sesión.
- `response_timeout_in_seconds: int` — timeout para `opencode run`.

### `ClassError(Exception)`
Definida como “Error in `simple_assist.toml` configuration”.

### `ConfigManager`
- `__init__(config_file: Path)`.
- `load() -> AssistConfig`: lee TOML y construye `AssistConfig`.

## Dependencias
- stdlib: `tomllib`, `dataclasses`, `pathlib`.

## Formato esperado
```toml
name = "Asistente"
model = "opencode/big-pickle"
memory_in_days = 4
response_timeout_in_seconds = 60
```

## Limitaciones / notas (estado actual)
- **Bug:** `_read_toml()` lanza `ConfigError`, pero la clase definida es `ClassError` (nombre inconsistente) → `NameError` en rutas de error.
- **Validación incompleta:** `_get_str`/`_get_int` existen como stubs y no se usan; `load()` hace acceso directo (`data["..."]`) y `int(...)` sin mensajes de validación.
- No valida: archivo ausente con mensaje propio usable, claves faltantes, tipos (`bool` como int), rangos (`memory_in_days >= 1`, timeout > 0), `name` vacío.
- `main.py` importa `ConfigError` desde este módulo; debe alinearse el nombre de excepción.
