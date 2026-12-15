# `core/agent_manager.py`

## Responsabilidad
Renderizar el contenido de `AGENTS.md` para el workdir del asistente usando una plantilla Jinja.

## API pública

### `AgentManager`
- `__init__(name: str, environment: Environment)`
  - Guarda `name` y `environment` como atributos públicos.
- `render_agents_md() -> list[str]` (anotación actual)
  - Carga `simple_assist_agents.md.jinja`.
  - Retorna `template.render()`.

## Dependencias
- Externa: `jinja2.Environment`.
- Plantilla: `templates/simple_assist_agents.md.jinja`.

## Uso
```python
env = Environment(loader=FileSystemLoader(paths.templates_dir))
agent_manager = AgentManager(name=config.name, environment=env)
content = agent_manager.render_agents_md()
```

## Limitaciones / notas
- El parámetro `name` no se pasa al template (código comentado); el template obtiene el nombre desde `simple_assist.toml` en el workdir.
- La anotación dice `list[str]` pero retorna `str` (resultado de Jinja).
- `Path` está importado y no se usa.
