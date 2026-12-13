"""Checks for site/docs.html (public launch, API/MCP docs, and NZ/AU waitlist page)."""
import os
import re
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def _read(name):
    return open(os.path.join(HERE, name), encoding="utf-8").read()


def test_docs_page_has_required_sections_notices_and_links():
    html = _read("docs.html")
    assert html.count("<h1") == 1, "page should have exactly one <h1>"
    for needle in (
        'href="./"',
        'href="terms.html"',
        'href="https://github.com/aashtonnz/land-query"',
        "https://api.landquery.totaralabs.com/mcp",
        'id="examples"',
        'id="waitlist"',
        'id="interest-form"',
        "Information only, never advice",
        "CC BY 4.0",
        "ODbL 1.0",
        "Australia",
        "1 m LiDAR",
    ):
        assert needle in html, f"missing {needle!r} in docs.html"
    assert "sidnetski" not in html.lower(), "docs.html must not reference sidnetski"
    # Style guide v1.2: no internal task/decision IDs in reader-facing copy
    assert not re.search(r"\b[TD]-\d{2,3}\b", html), "internal task/decision ID leaked into docs.html"


def test_docs_inline_javascript_parses_cleanly():
    html = _read("docs.html")
    scripts = re.findall(r"<script>(.*?)</script>", html, re.S)
    assert scripts, "expected inline script in docs.html"
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as f:
        f.write("\n".join(scripts))
        path = f.name
    try:
        res = subprocess.run(["node", "--check", path], capture_output=True, text=True)
        assert res.returncode == 0, res.stderr
    finally:
        os.unlink(path)


def test_docs_is_linked_and_copied_by_site_build_and_publish():
    map_html = _read("map.html")
    terms_html = _read("terms.html")
    build_map = _read("build_map.py")
    pub = _read("publish_full.sh")

    assert 'href="docs.html"' in map_html
    assert 'href="docs.html#waitlist"' in map_html
    assert 'href="docs.html"' in terms_html
    assert 'shutil.copy(os.path.join(here, "docs.html"), os.path.join(OUT, "docs.html"))' in build_map
    assert 'cp "$LQ/site/docs.html" "$OUT/site/docs.html"' in pub
    assert '"$OUT/site/docs.html" "$OUT/site/terms.html" "$OUT/site/BUILD.txt" .' in pub


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
