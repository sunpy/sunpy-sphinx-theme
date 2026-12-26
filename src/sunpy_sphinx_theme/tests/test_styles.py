import re

from sunpy_sphinx_theme.tests.helpers import stylesheet_hrefs


def test_inline_code_literal_resets_padding(sphinx_build_factory):
    """
    Test that inline code.literal resets upstream padding along with border and background.

    Given a built page using the sunpy theme
    When the generated stylesheets are inspected
    Then sunpy_style.css loads after pydata-sphinx-theme and resets code.literal padding to 0
    """
    sphinx_build = sphinx_build_factory("base").build()
    html = sphinx_build.html_tree("index.html")
    hrefs = stylesheet_hrefs(html)

    pydata_index = next(i for i, href in enumerate(hrefs) if "pydata-sphinx-theme.css" in href)
    sunpy_index = next(i for i, href in enumerate(hrefs) if "sunpy_style.css" in href)
    assert sunpy_index > pydata_index

    css = (sphinx_build.outdir / "_static" / "sunpy_style.css").read_text(encoding="utf-8")
    match = re.search(r"code\.literal\s*\{([^}]*)\}", css)
    assert match is not None
    rule_body = match.group(1)
    assert "border: none;" in rule_body
    assert "background-color: inherit;" in rule_body
    assert "padding: 0;" in rule_body
