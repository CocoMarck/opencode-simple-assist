# `core/open_code_manager.py`

## Responsabilidad
Encapsular llamadas al CLI `opencode` para listar modelos, consultar sesiones y ejecutar prompts (`run`) en un workdir fijo.

## API pública

### `OpenCodeManager`
- `__init__(timeout: float, workdir: Path)`
  - `timeout`: segundos máximos para `opencode run`.
  - `workdir`: `cwd` usado por los comandos.

- `get_models() -> list[str]`
  - Ejecuta `opencode models`.
  - Devuelve líneas no vacías (`owner/model`).

- `get_models_dict() -> dict`
  - Intenta agrupar modelos por dueño (`dict[str, list[str]]`).

- `exist_model(model: str) -> bool`

- `get_session_list() -> list[dict]`
  - Ejecuta `opencode session list --format json` en `workdir`.
  - Parse JSON con `json.loads`.

- `exists_session_by_id(id: str) -> bool`
- `exists_session_by_title(title: str) -> bool` (primera coincidencia)
- `get_session_id_by_title(title: str) -> str` (primera coincidencia o excepción)

- `run_by_title(title, prompt, agent="plan", model="") -> subprocess.CompletedProcess`
  - `opencode run --agent ... --dir <workdir> --model <model> --title <title> <prompt>`
- `run_by_id(session_id, prompt, agent="plan", model="") -> subprocess.CompletedProcess`
  - Usa `--session <id>`.

## Dependencias
- stdlib: `pathlib`, `subprocess`, `json`.
- Externa runtime: binario `opencode` en PATH.

## Uso
```python
oc = OpenCodeManager(timeout=60, workdir=paths.workdir)
r = oc.run_by_title("assist-2026-12-14", "hola", agent="plan", model="")
print(r.stdout)
```

## Limitaciones / notas
- `get_models()` no usa `check=True` ni valida `returncode/stderr`.
- `get_models_dict()` tiene bug: `index == max(sections)` compara `int` con `str`; además agrupa mal para rutas con más de 2 segmentos.
- `get_session_list()` asume JSON válido; falla si stdout está vacío o hay error del CLI.
- `exists_session_by_title/get_session_id_by_title` recorren toda la lista (ok para tamaños chicos).
- `run_by_*` usa `capture_output=True`, `text=True`, `timeout`; no usa `check=True` (el error se ve por `returncode/stderr`).
- El timeout alto/bajo es tradeoff: evita cuelgues, pero puede cortar tareas largas.