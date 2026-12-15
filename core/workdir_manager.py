import os
import shutil
from pathlib import Path

from core.agent_manager import AgentManager
import difflib

APP_DIR = "simple_assist"

class WorkdirManager:
    def __init__( self, root: Path, agent_manager: AgentManager, config_file: Path ):
        self._workdir = root
        self._agent_manager = agent_manager
        self._agents_file = self._workdir.joinpath("AGENTS.md")
        self._config_file = config_file
        
    @property # Esto es para que jale como propiedad. Como si fuera code `C`.
    def workdir(self) -> Path:
        return self._workdir
    
    def ensure(self) -> Path:
        '''
        Crear el directorio si no existe, y lo devuelve
        '''
        self._workdir.mkdir(parents=True, exist_ok=True)
        self._save_agents_file()
        self._save_config_file()
        return self._workdir
    
    def _save_agents_file(self):
        exists = self._agents_file.exists()
        if exists:
            if self._diff_in_agents_file():
                self._write_agents_file()
        else:
            self._write_agents_file()
            

    def _write_agents_file(self):
        with open(self._agents_file, "w") as file:
            file.write( self._agent_manager.render_agents_md() )
    
    def _diff_in_agents_file(self) -> bool:
        # Determina si hay diferencias el agents
        with (
            open(self._agents_file, "r") as f1, 
            open(self._agent_manager.filename(), "r") as f2):
            lines1 = f1.readlines()
            lines2 = f2.readlines()
        diff = difflib.unified_diff(lines1, lines2)
        return next(diff, None) is not None
        
    def _save_config_file(self):
        if self._config_file.exists():
            shutil.copyfile(
                self._config_file, self._workdir.joinpath(self._config_file.name) )
