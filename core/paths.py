from dataclasses import dataclass
from pathlib import Path
import os

@dataclass(frozen=True)
class AppPaths:
    project_root: Path 
    templates_dir: Path
    config_file: Path
    main_window_ui_file: Path
    model_dir: Path
    workdir: Path

    @classmethod
    def defaults(cls) -> "AppPaths":
        project_root = Path(__file__).resolve().parent.parent
        #xdg_data_home = os.environ.get("XDG_DATA_HOME") # Legacy
        home_local_share_dir = Path.home().joinpath(".local", "share")
        return cls(
            project_root=project_root,
            templates_dir=project_root.joinpath("templates"),
            config_file=project_root.joinpath("config", "simple_assist.toml"),
            main_window_ui_file=project_root.joinpath("views", "main_window.ui"),
            model_dir=project_root.joinpath("models", "vosk-model-small-es-0.42"),
            workdir=home_local_share_dir.joinpath("simple_assist"))


