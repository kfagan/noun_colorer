from .coloring import color_article, color_dataframe, color_word, wrap_span
from .plural_diff import color_plural_differences
from .rules import (
    ARTICLE_COLOR_MAP,
    ColorRules,
    DIFF_COLOR,
    FEM_COLOR,
    MASC_COLOR,
    NEUT_COLOR,
    default_rules,
)

__all__ = [
    "ARTICLE_COLOR_MAP",
    "ColorRules",
    "DIFF_COLOR",
    "FEM_COLOR",
    "MASC_COLOR",
    "NEUT_COLOR",
    "color_article",
    "color_dataframe",
    "color_plural_differences",
    "color_word",
    "default_rules",
    "wrap_span",
]