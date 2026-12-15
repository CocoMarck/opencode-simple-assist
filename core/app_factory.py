from dataclasses import dataclass

from jinja2 import Environment, FileSystemLoader
from vosk import Model

# Path
from core.paths import AppPaths

# Audio things
from core.microphone_recorder import MicrophoneRecorder

# TTS
from core.espeak_manager import EspeakManager

# STT
from core.vosk_manager import VoskManager
from core.speech_to_text import SpeechToText
from core.voice_listener import VoiceListener
from core.command_capturer import CommandCapturer

# Simple Assist
from core.agent_manager import AgentManager
from core.config_manager import AssistConfig
from core.open_code_manager import OpenCodeManager
from core.simple_voice_assist import SimpleVoiceAssist
from core.simple_assist import SimpleAssist
from core.workdir_manager import WorkdirManager
from core.speech_to_text import SpeechToText

# Constantes
AUDIO_SAMPLE_RATE = 16000
COMMAND_TIMEOUT_SECONDS = 7.0

@dataclass
class AppContext:
    config: AssistConfig
    paths: AppPaths
    stt: SpeechToText
    simple_assist: SimpleAssist
    simple_voice_assist: SimpleVoiceAssist

class AppFactory:
    def __init__(self, config: AssistConfig, paths: AppPaths):
        self._config = config
        self._paths = paths

        self.espeak_manager = EspeakManager()

        # Workdir
        self._environment = Environment( 
            loader=FileSystemLoader(self._paths.templates_dir) )
        self.agent_manager = AgentManager(
            name=self._config.name, environment=self._environment)
        self.workdir_manager = WorkdirManager(
            self._paths.workdir, self.agent_manager, self._paths.config_file)
        
    # Privadas
    def _ensure_workdir(self):
        # Asegurar directorio de trabajo, y data de agent_manager.
        self._environment = Environment( 
            loader=FileSystemLoader(self._paths.templates_dir) )
        self.agent_manager.name = self._config.name
        self.agent_manager.environment = self._environment
        self.workdir_manager.ensure()
    
    def _build_open_code_manager(self) -> OpenCodeManager:
        # Construir open code manager
        return OpenCodeManager(
            timeout=self._config.response_timeout_in_seconds,
            workdir=self._paths.workdir
        )
    
    def _build_simple_assist( 
        self, open_code_manager: OpenCodeManager) -> SimpleAssist:
        # Construir simple assist
        return SimpleAssist(
            open_code_manager=open_code_manager, espeak_manager=self.espeak_manager,
            memory_in_days=self._config.memory_in_days, model=self._config.model)
    
    # Publico
    def build_simple_assist(self) -> SimpleAssist:
        self._ensure_workdir()
        return self._build_simple_assist(
            self._build_open_code_manager(), EspeakManager())
    
    def build(self) -> AppContext:
        # Construir todos los módulos necesarios
        self._ensure_workdir()
        microphone_recorder = MicrophoneRecorder(AUDIO_SAMPLE_RATE)
        vosk_manager = VoskManager(
            Model(str(self._paths.model_dir)), AUDIO_SAMPLE_RATE)
        voice_listener = VoiceListener(
            vosk_manager=vosk_manager,
            microphone_recorder=microphone_recorder,
            keyword=self._config.name.lower().strip(),
            on_command=None)
        stt = SpeechToText( 
            vosk_manager=vosk_manager, microphone_recorder=microphone_recorder )
        
        open_code_manager = self._build_open_code_manager()
        
        simple_assist = self._build_simple_assist(
            open_code_manager)
        simple_voice_assist = SimpleVoiceAssist(
            stt=stt,
            seconds=COMMAND_TIMEOUT_SECONDS,
            voice_listener=voice_listener,
            open_code_manager=open_code_manager,
            espeak_manager=self.espeak_manager,
            memory_in_days=self._config.memory_in_days,
            model=self._config.model)

        return AppContext(
            config=self._config, paths=self._paths, stt=stt, 
            simple_assist=simple_assist, simple_voice_assist=simple_voice_assist)
        
