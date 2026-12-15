# `core/app_factory.py`

## Responsabilidad
Composition root. Crea y conecta las dependencias de la aplicación y devuelve un `AppContext` listo para usar por `main.py`.

## API pública

### Constantes
- `AUDIO_SAMPLE_RATE = 16000`
- `COMMAND_TIMEOUT_SECONDS = 7.0`

### `AppContext` (`@dataclass`)
Contenedor de objetos construidos:
- `config: AssistConfig`
- `paths: AppPaths`
- `stt: SpeechToText`
- `simple_assist: SimpleAssist`
- `simple_voice_assist: SimpleVoiceAssist`

### `AppFactory`
- `__init__(config: AssistConfig, paths: AppPaths)`
  - Guarda config/paths.
  - Crea `EspeakManager`.
  - Crea `Environment` Jinja, `AgentManager` y `WorkdirManager`.
- `build() -> AppContext`
  - Asegura workdir.
  - Crea `MicrophoneRecorder`, `Model` (Vosk), `VoskManager`, `VoiceListener`, `SpeechToText`.
  - Crea `OpenCodeManager`, `SimpleAssist`, `SimpleVoiceAssist`.
  - Devuelve `AppContext`.
- `build_simple_assist() -> SimpleAssist`
  - Asegura workdir y construye un `SimpleAssist` mínimo (sin STT/Vosk/listener).

### Métodos internos
- `_ensure_workdir()`: re-crea `Environment`, actualiza `agent_manager.name/environment` y llama `workdir_manager.ensure()`.
- `_build_open_code_manager()`: usa `config.response_timeout_in_seconds` y `paths.workdir`.
- `_build_simple_assist(open_code_manager)`: inyecta `EspeakManager`, `memory_in_days`, `model`.

## Dependencias
- Internas: `paths`, `config_manager`, `microphone_recorder`, `espeak_manager`, `vosk_manager`, `speech_to_text`, `voice_listener`, `command_capturer` (importado), `agent_manager`, `open_code_manager`, `simple_voice_assist`, `simple_assist`, `workdir_manager`.
- Externas: `jinja2`, `vosk`.

## Uso
```python
paths = AppPaths.defaults()
config = ConfigManager(paths.config_file).load()
context = AppFactory(config, paths).build()
context.simple_voice_assist.loop()
```

## Limitaciones / notas (estado actual)
- `CommandCapturer` y `SpeechToText` están importados dos veces; `CommandCapturer` no se usa.
- `_ensure_workdir()` recrea `Environment` y reasigna propiedades del `AgentManager` en cada build/ensure.
- `build_simple_assist()` llama `_build_simple_assist(self._build_open_code_manager(), EspeakManager())` pero `_build_simple_assist(...)` acepta solo `(open_code_manager)`; además instancia un `EspeakManager` extra (no el `self.espeak_manager`).
- `build()` siempre carga el modelo Vosk; no hay camino lazy para casos solo texto/GUI sin voz.
- No maneja errores de carga de modelo/config ausente (eso queda al llamador).
