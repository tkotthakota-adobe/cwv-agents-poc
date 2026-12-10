"""Render dist/index.html from src/: page.html with each {{name}} replaced by src/components/<name>.html."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def render(root: Path = ROOT) -> str:
    page = (root / "src" / "page.html").read_text(encoding="utf-8").rstrip("\n")

    def include(match: re.Match) -> str:
        return (root / "src" / "components" / f"{match.group(1)}.html").read_text(encoding="utf-8").rstrip("\n")

    return re.sub(r"\{\{([a-z0-9-]+)\}\}", include, page)


if __name__ == "__main__":
    out = ROOT / "dist" / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_bytes(render().encode("utf-8"))
    print(out)
