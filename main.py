import os, sys, random, time
from pathlib import Path
from jinja2 import Template, Environment, FileSystemLoader

# Views QT
from PyQt6.QtWidgets import QApplication
from views.main_window import MainWindow

# Vosk
from vosk import Model

# Audio things
from core.microphone_recorder import MicrophoneRecorder

# STT
from core.vosk_manager import VoskManager
from core.speech_to_text import SpeechToText
from core.voice_listener import VoiceListener
from core.command_capturer import CommandCapturer

# TTS
from core.espeak_manager import EspeakManager

# Simple Assist
from core.open_code_manager import OpenCodeManager
from core.simple_voice_assist import SimpleVoiceAssist
from core.simple_assist import SimpleAssist
from core.workdir_manager import WorkdirManager
from core.agent_manager import AgentManager
from core.speech_to_text import SpeechToText
from tts import markdown

# Path
from core.paths import AppPaths

# Config
from core.config_manager import ConfigManager

# ------------------------------------------------------------------------------

# Directorios
paths = AppPaths.defaults()
base = Path().parent.absolute()
print(paths.workdir)
print(paths.templates_dir)

# Init Templates
environment = Environment(loader=FileSystemLoader(paths.templates_dir))

# Constantes
SAMPLE_RATE = 16000

# Init config
config_manager = ConfigManager(paths.config_file)
config = config_manager.load()
print(type(config))

# Palabra clave, para recibir ordenes.
keyword = config.name
timeout = config.response_timeout_in_seconds

# Inicializar audio things
microphone_recorder = MicrophoneRecorder(SAMPLE_RATE)

# Inicializar stt
model = Model("./models/vosk-model-small-es-0.42")
vosk_manager = VoskManager(model, SAMPLE_RATE)
voice_listener = VoiceListener(
    vosk_manager=vosk_manager, microphone_recorder=microphone_recorder,
    keyword=keyword.lower().strip(), on_command=None)
command_capturer = CommandCapturer(
    vosk_manager=vosk_manager, microphone_recorder=microphone_recorder)
stt = SpeechToText(
    vosk_manager=vosk_manager, microphone_recorder=microphone_recorder)

# Inicializar simple assist dirs
agent_manager = AgentManager(name=keyword, environment=environment)
workdir_manager = WorkdirManager(paths.workdir, agent_manager, paths.config_file)
workdir_manager.ensure()

# Inicializar simple assist
open_code_manager = OpenCodeManager(timeout=timeout, workdir=paths.workdir)
espeak_manager = EspeakManager()
simple_voice_assist = SimpleVoiceAssist(
    stt=stt, seconds=7.0, voice_listener=voice_listener,
    open_code_manager=open_code_manager, espeak_manager=espeak_manager,
    memory_in_days=config.memory_in_days, model=config.model )
simple_assist = SimpleAssist(
    open_code_manager=open_code_manager, espeak_manager=espeak_manager, 
    memory_in_days=config.memory_in_days, model=config.model)

# ------------------------------------------------------------------------------

# Debug normalize text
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
test_normalizer = False
test_simple_assist = False
if test_normalizer:
    print("Raw text:", markdown_text)
    if False:
        espeak_manager.speak(markdown.normalize( markdown_text))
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
    
    simple_assist.request(text)

# ------------------------------------------------------------------------------

# Views app
def main():
    app = QApplication( sys.argv )
    main_window = MainWindow(paths.main_window_ui_file, simple_assist, stt)
    main_window.show()
    sys.exit( app.exec() )
test_listener = True
if __name__ == '__main__':
    if test_listener:
        print("\n\nSTARTING TEST OF VOICE LISTENER...")
        simple_voice_assist.loop()
    else:
        main()