from __future__ import annotations

from difflib import SequenceMatcher
import html
from typing import Any

from .coloring import _is_missing, wrap_span
from .rules import DIFF_COLOR


def color_plural_differences(
    singular: Any,
    plural: Any,
    *,
    color: str = DIFF_COLOR,
    case_sensitive: bool = True,
    escape: bool = True,
    bold: bool = True,
) -> str:
    """Compare singular and plural nouns and color only spelling differences in plural."""
    if _is_missing(plural):
        return ""
    plural_str = str(plural).strip()
    if _is_missing(singular):
        return html.escape(plural_str) if escape else plural_str

    singular_str = str(singular).strip()
    a = singular_str if case_sensitive else singular_str.lower()
    b = plural_str if case_sensitive else plural_str.lower()

    matcher = SequenceMatcher(None, a, b, autojunk=False)
    parts: list[str] = []

    for tag, _i1, _i2, j1, j2 in matcher.get_opcodes():
        segment = plural_str[j1:j2]
        if tag == "equal":
            parts.append(html.escape(segment) if escape else segment)
        elif tag in ("replace", "insert"):
            parts.append(wrap_span(segment, color, escape=escape, bold=bold))
        elif tag == "delete":
            # Singular-only characters are omitted so only plural differences are colored.
            continue

    return "".join(parts)