from pathlib import Path


class _Prompts:
    def __init__(self):
        self._dir = Path(__file__).parent

    def get(self, name: str) -> str:
        path = self._dir / f"{name}.md"
        return path.read_text()


prompts = _Prompts()
