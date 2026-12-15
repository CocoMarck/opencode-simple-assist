from pathlib import Path
from jinja2 import Environment

class AgentManager:
    def __init__(self, name: str, environment: Environment):
        self.name = name
        self.environment = environment
    
    def render_agents_md(self) -> list[str]:
        template = self.environment.get_template("simple_assist_agents.md.jinja")
        #info = {"name": self._name}
        #return template.render(info)
        return template.render()
    
    def filename(self) -> Path:
        template = self.environment.get_template("simple_assist_agents.md.jinja")
        return Path(template.filename)