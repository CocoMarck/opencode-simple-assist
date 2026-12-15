# `core/espeak_manager.py`

## Responsabilidad
Reproducir texto por TTS usando `espeak-ng` en español.

## API pública

### `EspeakManager`
- `__init__()`: sin estado.
- `speak(text: str)`: ejecuta `espeak-ng -v es '<text>'` vía `os.system` e imprime el comando.

## Dependencias
- stdlib: `os`.
- Externa runtime: `espeak-ng` instalado en el sistema.

## Limitaciones / notas
- Usa `os.system` con interpolación directa del texto: comillas simples/apóstrofes y contenido malicioso pueden romper el comando (riesgo de inyección de shell).
- No captura errores/return code.
- Bloqueante hasta que termina de hablar.
- La voz/idioma está fijo a `es`.