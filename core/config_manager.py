import tomllib
from dataclasses import dataclass
from pathlib import Path

class ConfigError(Exception):
    """Error in `simple_assist.toml` configuration"""

@dataclass(frozen=True)
class AssistConfig:
    name: str
    model: str
    memory_in_days: int
    response_timeout_in_seconds: int


class ConfigManager:
    def __init__(self, config_file: Path):
        self._config_file = config_file

    def _read_toml(self) -> dict:
        try:
            with open(self._config_file, "rb") as file:
                return tomllib.load(file)
        except FileNotFoundError as exc:
            raise ConfigError(f"Don't exists the config file: {self._config_file}")
        except tomllib.TOMLDecodeError as exc:
            raise ConfigError(
                f"Invalid TOML in {self._config_file}: {exc}" ) from exc
    
    def load(self) -> AssistConfig:
        data = self._read_toml()
        return AssistConfig(
            name=data["name"], model=data["model"], 
            memory_in_days=int(data["memory_in_days"]), 
            response_timeout_in_seconds=int(data["response_timeout_in_seconds"]) )
    
    # Validators | POR AHORA SIN VALIDADORES
    def _get_str(self, data: dict, key: str) -> str:
        return ""
    
    def _get_int(self, data: dict, key: str, minimum: int) -> int:
        return 1