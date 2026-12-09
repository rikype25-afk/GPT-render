"""Shared adapter contract."""
from dataclasses import dataclass


@dataclass
class EngineStatus:
    name: str
    available: bool
    executable: str | None
    note: str


class EngineAdapter:
    name = "base"
    executable_names = ()

    def inspect(self):
        from shutil import which
        for executable in self.executable_names:
            found = which(executable)
            if found:
                return EngineStatus(self.name, True, found, "Executable detected")
        return EngineStatus(self.name, False, None, "Runtime not detected on PATH")

    def validate(self, project):
        pass

    def estimate(self, project):
        return {
            "engine": self.name,
            "duration_seconds": project["duration_seconds"],
            "fps": project["fps"],
            "frames": round(project["duration_seconds"] * project["fps"]),
            "resolution": project.get("resolution", "1080p"),
        }

    def render(self, project, output):
        raise NotImplementedError(f"{self.name} production adapter is not implemented yet")
