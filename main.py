import os, sys, random

# Views QT
from PyQt6.QtWidgets import QApplication
from views.main_window import MainWindow

# TTS
from tts import markdown

# AppFactory dependencies
from core.paths import AppPaths
from core.config_manager import ConfigError, ConfigManager

# AppFactory
from core.app_factory import AppContext, AppFactory

# Texto debug
markdown_text = (
f'''
# Texto Markdown para debug.

<think>Pensando mucho</think>
```python
palabras = ['hola', 'mundo', 'python']
print(' '.join(sorted(palabras, key=len)))
```

Salida: `hola mundo python`

</think>Ya no quiero pensar.

Que cosas.

```planote
Mas código para trolear al normalizer.
```

PalabraFalsaDemasiadaLargaParaSerLeidaPorqueEsParaTrolearAlTTSPorqueElTTSTieneLimitesAsíComoLosHumanosJajaSaludosCreoQueYaSonMasDeCienCaracteres

Una pregunta realista ¿El porque del todo, es algo que importa?, ¿O la pregunta es la que importa?.

Esto que sigue de los dos puntos, no se debe leer: {"@$#*"*10}.

Ahora modo bilingüe: 
    - 这是中文.
    - Это русский язык.
    - זה רוסי.
    - Kjo është shqipe.
    - और मैं पहले से ही थक गया हूँ, लेकिन आखिरी उपाय के तौर पर, इंडियन, टेस्टी करी।.

Ahora un problema matemático con símbolos raros: x ≔ 15 ⊘ 3 = 5.

La verdad no se como implementar: "∈, "□", "∎", "≔", "ℝ", "⊹". Así que solo los mencionare a lo loco, a espera ya lo hice.

Ahora muchas letras para ver si limita cantidad de palabras: {"a e i o u "*500}.
''' )

# ------------------------------------------------------------------------------
paths = AppPaths.defaults()
config_manager = ConfigManager(paths.config_file)
app_factory = AppFactory(config_manager.load(), paths)
context = app_factory.build()

def run_voice():
    context.simple_voice_assist.loop()

def run_gui():
    app = QApplication(sys.argv)
    main_window = MainWindow(
        paths.main_window_ui_file, context.simple_assist, context.stt)
    main_window.show()
    sys.exit(app.exec())

def debug(test_normalizer=True, test_simple_assist=True):
    # Debug normalize text
    if test_normalizer:
        print("Raw text:", markdown_text)
        print("-"*100 + "\n\n")
        if False:
            app_factory.espeak_manager.speak(markdown.normalize( markdown_text))
        else:
            print("Normalized text:", markdown.normalize( markdown_text) )
    if test_simple_assist:
        text = random.choice([
            "Dime una frase aleatoria por favor.",
            "Dime un dato curioso sobre los seres vivos.",
            "Dime un dato curioso sobre los mecanismos de la tecnología humana.",
            "Haz un poco de freestyle. No la hagas adentro de una caja de código.",
            f"Dime para que sirve un {keyword}.",
            "Abre el navegador predeterminado porfavor. Ya sea una nueva pestaña si es que ya existe un proceso, o un proceso nuevo si es que no hay.",
            "Escribe unas tres lineas de código python. De lo que sea, y escribe su resultado. (Escribe en el chat, no escribas archivos) (Puedes usar tu sandbox para probar).",
            "Describe resolución de problema matemático, muy sencillo pero con símbolos matemáticos raros.",
            "Abre la aplicación calculadora.",
            "Reproduce algo de música, con la aplicación multimedia que prefieras.",
            "Hola, porfavor, simplemente escribe un poco de texto. Es por fines debug.",
        ])
        
        context.simple_assist.request(text)

# ------------------------------------------------------------------------------

def main():
    if "-h" in sys.argv or "--help" in sys.argv:
        print("--debug, --gui, --help. -h")
    elif "--debug" in sys.argv:
        debug(test_normalizer=True, test_simple_assist=False)
    elif "--gui" in sys.argv:
        run_gui()
    else:
        run_voice()

if __name__ == '__main__':
    main()