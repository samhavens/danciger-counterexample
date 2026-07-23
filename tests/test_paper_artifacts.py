from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).parents[1]
TEX = ROOT / "paper" / "dgk-a5-counterexample.tex"
PDF = ROOT / "output" / "pdf" / "dgk-a5-counterexample.pdf"


def test_latex_note_contains_the_claim_and_reproducibility_contract() -> None:
    source = TEX.read_text(encoding="utf-8")

    assert "A Negative Answer to Question A.5" in source
    assert r"\begin{theorem}" in source
    assert r"\label{thm:main}" in source
    assert "dgk-a5-exact-fixture.json" in source
    assert "does not formalize" in source


def test_checked_in_pdf_has_a_real_pdf_header_and_nontrivial_size() -> None:
    content = PDF.read_bytes()

    assert content.startswith(b"%PDF-")
    assert len(content) > 50_000
