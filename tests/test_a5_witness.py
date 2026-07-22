from __future__ import annotations

import sympy as sp

from dgk_a5.witness import (
    algebra_rank,
    centralizer_basis,
    explicit_witness,
    ping_pong_certificate,
    symmetric_square,
)


def test_symmetric_square_is_a_representation() -> None:
    witness = explicit_witness()
    a2 = witness["a2"]
    b2 = witness["b2"]

    assert symmetric_square(a2 * b2) == symmetric_square(a2) * symmetric_square(b2)


def test_fuchsian_blocks_preserve_the_exact_lorentz_form() -> None:
    witness = explicit_witness()
    q = witness["lorentz_form"]

    assert witness["a3"].det() == 1
    assert witness["b3"].det() == 1
    assert witness["a3"].T * q * witness["a3"] == q
    assert witness["b3"].T * q * witness["b3"] == q
    assert sorted(q.eigenvals().keys(), key=lambda x: float(x)) == [-2, 1, 2]


def test_central_generator_has_the_required_split_and_commutes() -> None:
    witness = explicit_witness()
    z4 = witness["z4"]

    assert (
        z4.charpoly().as_expr().factor()
        == (sp.Symbol("lambda") - 2) * (sp.Symbol("lambda") - 1) ** 3
    )
    assert witness["a4"] * z4 == z4 * witness["a4"]
    assert witness["b4"] * z4 == z4 * witness["b4"]


def test_fuchsian_block_is_absolutely_irreducible() -> None:
    witness = explicit_witness()
    generators = [witness["a3"], witness["b3"]]

    assert centralizer_basis(generators) == [sp.eye(3)]
    assert algebra_rank(generators) == 9


def test_rational_ping_pong_domains_have_strict_margins() -> None:
    certificate = ping_pong_certificate()

    assert set(certificate) == {
        "a_forward",
        "a_backward",
        "four_domains_disjoint",
    }
    assert all(margin > 0 for margin in certificate.values())
