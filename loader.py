"""Load and fill prompt templates. Standard library only."""
from pathlib import Path
from string import Template

PROMPT_DIR = Path(__file__).parent / "prompts"


def list_prompts():
    """Return {name: description} for every template."""
    return {p.stem: _read(p.stem)[0] for p in sorted(PROMPT_DIR.glob("*.md"))}


def _read(name):
    path = PROMPT_DIR / f"{name}.md"
    if not path.is_file():
        raise KeyError(f"Unknown prompt: {name}")
    header, body = path.read_text(encoding="utf-8").split("\n---\n", 1)
    return header.removeprefix("description:").strip(), body.strip()


def load(name, **values):
    """Fill a template. Raises KeyError if a variable is missing."""
    return Template(_read(name)[1]).substitute(values)


if __name__ == "__main__":
    for name, description in list_prompts().items():
        print(f"{name}: {description}")
