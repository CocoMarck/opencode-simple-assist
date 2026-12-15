# `core/workdir_manager.py`

## Responsabilidad
Asegurar el directorio de trabajo (sandbox) del asistente y colocar archivos base necesarios para OpenCode/agente.

## API pública

### Constante
- `APP_DIR = "simple_assist"` (definida, no usada).

### `WorkdirManager`
- `__init__(root: Path, agent_manager: AgentManager, config_file: Path)`
  - `root`: workdir destino.
  - `_agents_file`: `root/AGENTS.md`.
  - `_config_file`: config fuente a copiar.
- `workdir` (property) -> `Path`.
- `ensure() -> Path`
  - Crea el directorio (`mkdir parents=True, exist_ok=True`).
  - Guarda `AGENTS.md` si no existe.
  - Copia config si el origen existe.
  - Retorna el workdir.

### Métodos internos
- `_save_agents_file()`: solo escribe si `AGENTS.md` no existe.
- `_write_agents_file()`: renderiza con `AgentManager` y escribe el archivo.
- `_save_config_file()`: copia `config_file` al workdir conservando nombre.

## Dependencias
- Interna: `core.agent_manager.AgentManager`.
- stdlib: `os` (no usado), `shutil`, `pathlib`.

## Uso
```python
WorkdirManager(paths.workdir, agent_manager, paths.config_file).ensure()
```

## Limitaciones / notas
- Solo crea/copía cuando falta; no sincroniza actualizaciones (comportamiento actual). Hay una mejora pendiente acordada: reemplazar por comparación de tamaño en bytes.
- `_save_config_file()` copia siempre que el source exista (sobrescribe en cada `ensure()`).
- No maneja `requests.txt` (pendiente de producto/changelog).
- No valida permisos de escritura ni errores de copia/render.
