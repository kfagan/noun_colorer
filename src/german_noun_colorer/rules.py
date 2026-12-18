from dataclasses import dataclass

MASC_COLOR = "#8FD9FB"  # Blue
FEM_COLOR = "#FFA6C9"   # Pink
NEUT_COLOR = "#0BDAA9"  # Green
DIFF_COLOR = "#FFD166"  # Highlight for plural spelling differences

ARTICLE_COLOR_MAP: dict[str, str] = {
    "der": MASC_COLOR,
    "die": FEM_COLOR,
    "das": NEUT_COLOR,
}

MASC_ENDING_RULES = [
    "ismus", "iker", "loge", "ling", "ent", "ant", "ast", "är", "eur",
    "ich", "ig", "nom", "ist", "or", "er", "pf", "f", "us", "s",
]
FEM_ENDING_RULES = [
    "schaft", "keit", "heit", "isse", "ette", "tion", "sion", "ung",
    "tät", "anz", "enz", "ade", "age", "äne", "ive", "sis", "üre", "uze",
    "ei", "ie", "ik", "in", "ur", "a", "e",
]
NEUT_ENDING_RULES = [
    "chen", "lein", "ment", "tum", "nis", "tel", "um", "ma", "en", "o",
]
NEUT_BEGINNING_RULES = ["Ge"]


@dataclass(frozen=True)
class ColorRules:
    article_colors: dict[str, str]
    ending_rules: tuple[tuple[str, str], ...]
    beginning_rules: tuple[tuple[str, str], ...]


def default_rules() -> ColorRules:
    endings = (
        [(s, MASC_COLOR) for s in MASC_ENDING_RULES]
        + [(s, FEM_COLOR) for s in FEM_ENDING_RULES]
        + [(s, NEUT_COLOR) for s in NEUT_ENDING_RULES]
    )
    endings.sort(key=lambda item: len(item[0]), reverse=True)

    beginnings = [(p, NEUT_COLOR) for p in NEUT_BEGINNING_RULES]
    beginnings.sort(key=lambda item: len(item[0]), reverse=True)

    return ColorRules(
        article_colors=ARTICLE_COLOR_MAP,
        ending_rules=tuple(endings),
        beginning_rules=tuple(beginnings),
    )