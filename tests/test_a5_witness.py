from __future__ import annotations

import json
from copy import deepcopy
from pathlib import Path

import sympy as sp

from dgk_a5.__main__ import main
from dgk_a5.certificate import build_certificate, dumps_certificate, verify_certificate
from dgk_a5.witness import (
    algebra_rank,
    centralizer_basis,
    explicit_witness,
    ping_pong_certificate,
    symmetric_power,
    symmetric_square,
)


def test_symmetric_square_is_a_representation() -> None:
    witness = explicit_witness()
    a2 = witness["a2"]
    b2 = witness["b2"]

    assert symmetric_square(a2 * b2) == symmetric_square(a2) * symmetric_square(b2)
    assert symmetric_power(a2 * b2, 4) == symmetric_power(a2, 4) * symmetric_power(b2, 4)


def test_symmetric_fourth_blocks_preserve_the_exact_invariant_form() -> None:
    witness = explicit_witness()
    q = witness["invariant_form"]

    assert witness["a5"].det() == 1
    assert witness["b5"].det() == 1
    assert witness["a5"].T * q * witness["a5"] == q
    assert witness["b5"].T * q * witness["b5"] == q
    assert sorted(q.eigenvals().keys(), key=lambda x: float(x)) == [
        -6,
        sp.Rational(-3, 2),
        1,
        sp.Rational(3, 2),
        6,
    ]


def test_central_generator_has_the_required_split_and_commutes() -> None:
    witness = explicit_witness()
    z6 = witness["z6"]

    assert (
        z6.charpoly().as_expr().factor()
        == (sp.Symbol("lambda") - 2) * (sp.Symbol("lambda") - 1) ** 5
    )
    assert witness["a6"] * z6 == z6 * witness["a6"]
    assert witness["b6"] * z6 == z6 * witness["b6"]


def test_fuchsian_block_is_absolutely_irreducible() -> None:
    witness = explicit_witness()
    generators = [witness["a5"], witness["b5"]]

    assert centralizer_basis(generators) == [sp.eye(5)]
    assert algebra_rank(generators) == 25


def test_centralizer_basis_uses_column_major_vectorization() -> None:
    generator = sp.Matrix([[1, 1], [0, 1]])

    basis = centralizer_basis([generator])

    assert len(basis) == 2
    assert all(matrix * generator == generator * matrix for matrix in basis)


def test_rational_ping_pong_domains_have_strict_margins() -> None:
    certificate = ping_pong_certificate()

    assert set(certificate) == {
        "a_forward",
        "a_backward",
        "four_domains_disjoint",
    }
    assert all(margin > 0 for margin in certificate.values())


def test_exact_certificate_is_complete_and_deterministic() -> None:
    certificate = build_certificate()
    encoded = dumps_certificate(certificate)

    assert certificate["schema_version"] == 1
    assert certificate["construction"]["symmetric_power_degree"] == 4
    assert certificate["construction"]["dimensions"] == {"E": 5, "L": 1, "V": 6}
    assert certificate["exact_results"]["centralizer_dimension"] == 1
    assert certificate["exact_results"]["generated_algebra_rank"] == 25
    assert all(certificate["checks"].values())
    assert json.loads(encoded) == certificate
    assert encoded == dumps_certificate(build_certificate())
    assert encoded.endswith("\n")


def test_exact_certificate_recomputes_inputs_and_rejects_tampering() -> None:
    certificate = build_certificate()

    assert verify_certificate(certificate) == []

    tampered = deepcopy(certificate)
    tampered["exact_inputs"]["a2"][0][0] = "17"
    assert verify_certificate(tampered)


def test_exact_certificate_rejects_self_consistent_out_of_scope_inputs() -> None:
    inputs = deepcopy(build_certificate()["exact_inputs"])
    inputs["central_line"]["scale"] = "1"
    assert verify_certificate(build_certificate(inputs))

    inputs = deepcopy(build_certificate()["exact_inputs"])
    inputs["ping_pong"]["a_repelling"]["kind"] = "closed_interval"
    assert verify_certificate(build_certificate(inputs))


def test_checked_in_certificate_matches_exact_regeneration() -> None:
    artifact = Path(__file__).parents[1] / "artifacts" / "dgk-a5-exact-fixture.json"

    assert artifact.read_text(encoding="utf-8") == dumps_certificate()


def test_cli_verify_mode_accepts_exact_artifact_and_rejects_tampering(tmp_path: Path) -> None:
    certificate_path = tmp_path / "certificate.json"
    certificate_path.write_text(dumps_certificate(), encoding="utf-8")

    assert main(["--verify", str(certificate_path)]) == 0

    tampered = json.loads(certificate_path.read_text(encoding="utf-8"))
    tampered["exact_inputs"]["central_line"]["scale"] = "3"
    certificate_path.write_text(json.dumps(tampered), encoding="utf-8")
    assert main(["--verify", str(certificate_path)]) == 1
