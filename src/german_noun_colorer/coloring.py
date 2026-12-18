from __future__ import annotations

import html
from typing import Any

from .rules import ColorRules, default_rules


def _is_missing(value: Any) -> bool:
    if value is None:
        return True
    # Works for float('nan') and pandas NA without requiring pandas as a hard dep.
    return isinstance(value, float) and value != value


def wrap_span(text: str, color: str, *, escape: bool = True, bold: bool = True) -> str:
    content = html.escape(text) if escape else text
    weight = "font-weight:bold;" if bold else ""
    return f'<span style="color:{color}; {weight}">{content}</span>'


def color_article(
    article_val: Any,
    *,
    rules: ColorRules | None = None,
    escape: bool = True,
) -> str:
    if _is_missing(article_val):
        return ""
    active_rules = rules or default_rules()
    article = str(article_val).strip()
    color = active_rules.article_colors.get(article.lower())
    if color:
        return wrap_span(article, color, escape=escape)
    return html.escape(article) if escape else article


def color_word(
    word_val: Any,
    article_val: Any,
    *,
    rules: ColorRules | None = None,
    case_insensitive_affixes: bool = False,
    escape: bool = True,
) -> str:
    if _is_missing(word_val):
        return ""
    active_rules = rules or default_rules()
    word = str(word_val).strip()
    article = "" if _is_missing(article_val) else str(article_val).strip().lower()
    expected_color = active_rules.article_colors.get(article)

    if not expected_color:
        return html.escape(word) if escape else word

    word_cmp = word.lower() if case_insensitive_affixes else word

    # 1. Check beginnings (e.g., "Ge" in "Gepäck")
    for prefix, color in active_rules.beginning_rules:
        prefix_cmp = prefix.lower() if case_insensitive_affixes else prefix
        if color == expected_color and word_cmp.startswith(prefix_cmp) and len(word) > len(prefix):
            head = wrap_span(word[: len(prefix)], color, escape=escape)
            tail = html.escape(word[len(prefix) :]) if escape else word[len(prefix) :]
            return f"{head}{tail}"

    # 2. Check endings (e.g., "ung" in "Regierung")
    for suffix, color in active_rules.ending_rules:
        suffix_cmp = suffix.lower() if case_insensitive_affixes else suffix
        if color == expected_color and word_cmp.endswith(suffix_cmp) and len(word) > len(suffix):
            stem = word[: -len(suffix)]
            ending = word[-len(suffix) :]
            stem_out = html.escape(stem) if escape else stem
            return f"{stem_out}{wrap_span(ending, color, escape=escape)}"

    return html.escape(word) if escape else word


def color_dataframe(
    df: Any,
    *,
    article_col: str = "article",
    word_col: str = "german",
    rules: ColorRules | None = None,
) -> Any:
    active_rules = rules or default_rules()
    out = df.copy()
    out["colored_article"] = out[article_col].apply(
        lambda v: color_article(v, rules=active_rules)
    )
    out["colored_german"] = [
        color_word(w, a, rules=active_rules)
        for w, a in zip(out[word_col], out[article_col])
    ]
    return out