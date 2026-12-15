# `core/paths.py`

## Responsabilidad
Centraliza las rutas del proyecto y del directorio de trabajo del asistente. Evita hardcodear paths en `main.py`.

## API pública

### `AppPaths` (`@dataclass(frozen=True)`)
Campos:
- `project_root: Path` — raíz del repo (calculada desde `core/paths.py`).
- `templates_dir: Path` — `project_root/templates`.
- `config_file: Path` — `project_root/config/simple_assist.toml`.
- `main_window_ui_file: Path` — `project_root/views/main_window.ui`.
- `model_dir: Path` — `project_root/models/vosk-model-small-es-0.42`.
- `workdir: Path` — directorio sandbox del asistente.

### `AppPaths.defaults() -> AppPaths`
- Resuelve `project_root` con `Path(__file__).resolve().parent.parent` (independiente del `cwd`).
- Define `workdir` como `~/.local/share/simple_assist`.

## Dependencias
- stdlib: `dataclasses`, `pathlib`, `os` (importado; `XDG_DATA_HOME` está comentado como legacy).

## Uso
```python
paths = AppPaths.defaults()
config = ConfigManager(paths.config_file).load()
```

## Limitaciones / notas
- No considera `XDG_DATA_HOME`; usa siempre `~/.local/share`.
- No valida existencia de rutas/modelo; el fallo aparece al consumirlas (p. ej. cargar modelo Vosk).
- Nombre del método: `defaults()` (plural) en código actual.
