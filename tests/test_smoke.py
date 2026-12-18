import math
import pandas as pd
import pytest
from german_noun_colorer import color_word


from german_noun_colorer import (
    ARTICLE_COLOR_MAP,
    DIFF_COLOR,
    color_article,
    color_dataframe,
    color_plural_differences,
    color_word,
)


def test_smoke_coloring_and_plural_diffs():
    fem_article = color_article("die")
    fem_ending = color_word("Regierung", "die")
    neut_prefix = color_word("Gepäck", "das")
    plural_umlaut = color_plural_differences("Haus", "Häuser")
    plural_suffix = color_plural_differences("Frau", "Frauen")
    missing = color_word(math.nan, "der")

    assert ARTICLE_COLOR_MAP["die"] in fem_article
    assert ARTICLE_COLOR_MAP["die"] in fem_ending
    assert ARTICLE_COLOR_MAP["das"] in neut_prefix
    assert plural_umlaut == (
        f'H<span style="color:{DIFF_COLOR}; font-weight:bold;">ä</span>'
        f'us<span style="color:{DIFF_COLOR}; font-weight:bold;">er</span>'
    )
    assert plural_suffix == (
        f'Frau<span style="color:{DIFF_COLOR}; font-weight:bold;">en</span>'
    )
    assert missing == ""


def test_smoke_dataframe_and_csv_roundtrip(tmp_path):
    df = pd.DataFrame(
        [
            {"article": "der", "german": "Lehrer", "plural": "Lehrer"},
            {"article": "die", "german": "Regierung", "plural": "Regierungen"},
            {"article": "das", "german": "Gepäck", "plural": "Gepäcke"},
        ]
    )

    out = color_dataframe(df)
    out["colored_plural"] = [
        color_plural_differences(s, p)
        for s, p in zip(df["german"], df["plural"])
    ]

    output_csv = tmp_path / "colored.csv"
    out.to_csv(output_csv, index=False)

    reloaded = pd.read_csv(output_csv)
    assert {"colored_article", "colored_german", "colored_plural"} <= set(reloaded.columns)
    assert len(reloaded) == 3


@pytest.mark.parametrize(
    "word,article",
    [
        # Starts with neuter "Ge-", but noun is masculine or feminine
        ("Gedanke", "der"),
        ("Gefahr", "die"),
        # Ends with masculine "-er", but noun is feminine or neuter
        ("Mutter", "die"),
        ("Fenster", "das"),
        # Ends with feminine "-e", but noun is masculine
        ("Name", "der"),
        # Ends with neuter "-en", but noun is masculine
        ("Garten", "der"),
    ],
)
def test_no_mismatched_affix_coloring(word, article):
    result = color_word(word, article)
    assert result == word
    assert "<span" not in result