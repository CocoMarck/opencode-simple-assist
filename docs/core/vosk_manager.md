# `core/vosk_manager.py`

## Responsabilidad
Crear reconocedores Vosk (`KaldiRecognizer`) configurados para el modelo y sample rate de la app.

## API pública

### `VoskManager`
- `__init__(model: Model, sample_rate: float)`
  - Guarda modelo y tasa de muestreo.
- `get_recognizer(grammar: list[str] | None = None) -> KaldiRecognizer`
  - Crea recognizer nuevo.
  - Si hay `grammar`, aplica `SetGrammar(json.dumps(grammar))`.
  - Desactiva palabras detalladas (`SetWords(False)`).

## Dependencias
- Externa: `vosk.Model`, `vosk.KaldiRecognizer`.
- stdlib: `json`.

## Uso
```python
vm = VoskManager(Model(str(paths.model_dir)), 16000)
rec = vm.get_recognizer(["asistente", "[unk]"])
```

## Notas
- La gramática restringida se usa para detección de keyword (barato y preciso para ese caso).
- No cachea recognizers; cada llamada crea uno nuevo.