import re

_H1_RE = re.compile(r"^\s*#\s+(.*)$")

def extract_title(markdown: str) -> str:
    """
    Find the first H1 ('# Title') and return the title text stripped.
    Raises ValueError if no H1 exists.
    """
    for line in markdown.splitlines():
        m = _H1_RE.match(line)
        if m:
            return m.group(1).strip()
    raise ValueError("No H1 title found in markdown")