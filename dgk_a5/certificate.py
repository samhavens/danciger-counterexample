"""Self-contained deterministic certificate for the exact DGK A.5 fixture."""

from __future__ import annotations

import json
from copy import deepcopy
from typing import Any

import sympy as sp

from dgk_a5.witness import algebra_rank, centralizer_basis, symmetric_power


def _scalar(value: sp.Expr) -> str:
    return sp.sstr(sp.factor(value))


def _rational(value: object) -> sp.Rational:
    if not isinstance(value, (str, int)):
        raise ValueError(f"expected a rational string, got {type(value).__name__}")
    return sp.Rational(value)


def _matrix(matrix: sp.Matrix) -> list[list[str]]:
    return [
        [_scalar(matrix[row, column]) for column in range(matrix.cols)]
        for row in range(matrix.rows)
    ]


def _parse_matrix(value: object) -> sp.Matrix:
    if not isinstance(value, list) or not value or not all(isinstance(row, list) for row in value):
        raise ValueError("expected a nonempty row-major matrix")
    rows = value
    width = len(rows[0])
    if width == 0 or any(len(row) != width for row in rows):
        raise ValueError("matrix rows must have one common positive width")
    return sp.Matrix([[_rational(entry) for entry in row] for row in rows])


def _mobius(matrix: sp.Matrix, coordinate: sp.Rational) -> sp.Rational:
    numerator = matrix[0, 0] * coordinate + matrix[0, 1]
    denominator = matrix[1, 0] * coordinate + matrix[1, 1]
    if denominator == 0:
        raise ValueError("a recorded interval endpoint maps to infinity")
    return sp.cancel(numerator / denominator)


def _default_inputs() -> dict[str, Any]:
    invariant_form = sp.Matrix(
        [
            [0, 0, 0, 0, 6],
            [0, 0, 0, sp.Rational(-3, 2), 0],
            [0, 0, 1, 0, 0],
            [0, sp.Rational(-3, 2), 0, 0, 0],
            [6, 0, 0, 0, 0],
        ]
    )
    return {
        "rational_encoding": "reduced p/q strings; matrices are row-major",
        "projective_action": "x=X/Y; [[a,b],[c,d]] sends x to (a*x+b)/(c*x+d)",
        "a2": _matrix(sp.diag(sp.Integer(16), sp.Rational(1, 16))),
        "conjugator": _matrix(sp.Matrix([[2, 1], [1, 1]])),
        "conjugation_rule": "b2 = conjugator * a2 * conjugator^-1",
        "symmetric_power": {
            "degree": 4,
            "ordered_basis": ["X^4", "X^3*Y", "X^2*Y^2", "X*Y^3", "Y^4"],
            "action": "matrix columns are images of ordered basis vectors",
        },
        "invariant_form": _matrix(invariant_form),
        "central_line": {"dimension": 1, "scale": "2"},
        "ping_pong": {
            "a_repelling": {"kind": "open_interval", "endpoints": ["-1/10", "1/10"]},
            "a_attracting": {
                "kind": "complement_of_closed_interval_in_RP1",
                "excluded_endpoints": ["-10", "10"],
            },
        },
    }


def _ping_pong_data(
    a2: sp.Matrix, conjugator: sp.Matrix, inputs: dict[str, Any]
) -> tuple[dict[str, str], dict[str, Any], bool]:
    if a2.shape != (2, 2) or conjugator.shape != (2, 2):
        raise ValueError("ping-pong matrices must be 2 by 2")
    if a2[0, 1] != 0 or a2[1, 0] != 0 or a2[1, 1] == 0:
        raise ValueError("the recorded ping-pong chart requires a diagonal a2")

    ping_pong = inputs["ping_pong"]
    repelling = [_rational(value) for value in ping_pong["a_repelling"]["endpoints"]]
    excluded = [_rational(value) for value in ping_pong["a_attracting"]["excluded_endpoints"]]
    repelling_lower, repelling_upper = repelling
    excluded_lower, excluded_upper = excluded
    scale = sp.cancel(a2[0, 0] / a2[1, 1])
    inverse_scale = sp.cancel(1 / scale)

    b_repelling = sorted(_mobius(conjugator, endpoint) for endpoint in repelling)
    b_attracting = sorted(_mobius(conjugator, endpoint) for endpoint in excluded)
    conjugator_c = conjugator[1, 0]
    if conjugator_c == 0:
        raise ValueError("the recorded ping-pong chart requires a finite conjugator pole")
    conjugator_pole = sp.cancel(-conjugator[1, 1] / conjugator_c)
    infinity_image = sp.cancel(conjugator[0, 0] / conjugator_c)
    separation_margins = (
        repelling_lower - excluded_lower,
        b_repelling[0] - repelling_upper,
        b_attracting[0] - b_repelling[1],
        excluded_upper - b_attracting[1],
    )
    inclusion_margins = {
        "a_forward_lower": excluded_lower - scale * repelling_lower,
        "a_forward_upper": scale * repelling_upper - excluded_upper,
        "a_backward_lower": inverse_scale * excluded_lower - repelling_lower,
        "a_backward_upper": repelling_upper - inverse_scale * excluded_upper,
        "four_domains_disjoint": min(separation_margins),
    }
    intervals = {
        "a_repelling": [_scalar(value) for value in repelling],
        "a_attracting_excluded": [_scalar(value) for value in excluded],
        "b_repelling": [_scalar(value) for value in b_repelling],
        "b_attracting": [_scalar(value) for value in b_attracting],
        "conjugator_pole": _scalar(conjugator_pole),
        "conjugator_infinity_image": _scalar(infinity_image),
    }
    correct_projective_components = (
        not repelling_lower <= conjugator_pole <= repelling_upper
        and excluded_lower < conjugator_pole < excluded_upper
        and b_attracting[0] < infinity_image < b_attracting[1]
    )
    strict = (
        scale > 0
        and correct_projective_components
        and repelling_lower < repelling_upper
        and excluded_lower < repelling_lower
        and repelling_upper < excluded_upper
        and all(margin > 0 for margin in inclusion_margins.values())
    )
    return (
        {name: _scalar(value) for name, value in inclusion_margins.items()},
        intervals,
        strict,
    )


def build_certificate(exact_inputs: dict[str, Any] | None = None) -> dict[str, Any]:
    """Compute every claimed algebraic output from the certificate's seed data."""

    if exact_inputs is None:
        exact_inputs = _default_inputs()
    exact_inputs = deepcopy(exact_inputs)

    a2 = _parse_matrix(exact_inputs["a2"])
    conjugator = _parse_matrix(exact_inputs["conjugator"])
    invariant_form = _parse_matrix(exact_inputs["invariant_form"])
    degree = int(exact_inputs["symmetric_power"]["degree"])
    central_scale = _rational(exact_inputs["central_line"]["scale"])
    b2 = conjugator * a2 * conjugator.inv()
    a_block = symmetric_power(a2, degree)
    b_block = symmetric_power(b2, degree)
    block_dimension = degree + 1
    a_full = sp.diag(a_block, sp.Integer(1))
    b_full = sp.diag(b_block, sp.Integer(1))
    central = sp.diag(*([sp.Integer(1)] * block_dimension), central_scale)
    generators = [a_block, b_block]
    centralizer = centralizer_basis(generators)
    eigenvalues = invariant_form.eigenvals()
    signature = {
        "positive": sum(multiplicity for value, multiplicity in eigenvalues.items() if value > 0),
        "negative": sum(multiplicity for value, multiplicity in eigenvalues.items() if value < 0),
        "zero": sum(multiplicity for value, multiplicity in eigenvalues.items() if value == 0),
    }
    symbol = sp.Symbol("lambda")
    expected_charpoly = (symbol - central_scale) * (symbol - 1) ** block_dimension
    generated_rank = algebra_rank(generators)
    ping_pong_margins, ping_pong_intervals, ping_pong_strict = _ping_pong_data(
        a2, conjugator, exact_inputs
    )

    checks = {
        "declared_conventions_supported": (
            exact_inputs["rational_encoding"] == "reduced p/q strings; matrices are row-major"
            and exact_inputs["projective_action"]
            == "x=X/Y; [[a,b],[c,d]] sends x to (a*x+b)/(c*x+d)"
            and exact_inputs["conjugation_rule"] == "b2 = conjugator * a2 * conjugator^-1"
            and exact_inputs["symmetric_power"]["action"]
            == "matrix columns are images of ordered basis vectors"
            and degree == 4
            and exact_inputs["symmetric_power"]["ordered_basis"]
            == ["X^4", "X^3*Y", "X^2*Y^2", "X*Y^3", "Y^4"]
            and exact_inputs["central_line"]["dimension"] == 1
            and central_scale > 1
            and exact_inputs["ping_pong"]["a_repelling"]["kind"] == "open_interval"
            and exact_inputs["ping_pong"]["a_attracting"]["kind"]
            == "complement_of_closed_interval_in_RP1"
        ),
        "symmetric_power_homomorphism": (symmetric_power(a2 * b2, degree) == a_block * b_block),
        "determinants_one": (
            a2.det() == 1
            and b2.det() == 1
            and conjugator.det() == 1
            and a_block.det() == 1
            and b_block.det() == 1
        ),
        "invariant_form_preserved": (
            invariant_form.shape == (block_dimension, block_dimension)
            and a_block.T * invariant_form * a_block == invariant_form
            and b_block.T * invariant_form * b_block == invariant_form
        ),
        "invariant_form_nondegenerate_signature_3_2": signature
        == {"positive": 3, "negative": 2, "zero": 0},
        "central_spectrum_5_plus_1": central.charpoly().as_expr().factor() == expected_charpoly,
        "central_generator_commutes": (
            a_full * central == central * a_full and b_full * central == central * b_full
        ),
        "simultaneous_centralizer_scalar": centralizer == [sp.eye(block_dimension)],
        "generated_algebra_is_full": generated_rank == block_dimension**2,
        "ping_pong_certificate_strict": ping_pong_strict,
    }

    return {
        "schema_version": 1,
        "claim": "Exact algebraic fixture for the proposed negative answer to DGK Question A.5",
        "scope": (
            "These exact checks certify the rational matrix and Schottky ingredients. "
            "The open-neighborhood and convex-geometric arguments are proved separately."
        ),
        "construction": {
            "symmetric_power_degree": degree,
            "dimensions": {"E": block_dimension, "L": 1, "V": block_dimension + 1},
            "central_scale": _scalar(central_scale),
        },
        "exact_inputs": exact_inputs,
        "derived_outputs": {
            "b2": _matrix(b2),
            "a5": _matrix(a_block),
            "b5": _matrix(b_block),
            "central_generator_z6": _matrix(central),
            "centralizer_basis": [_matrix(matrix) for matrix in centralizer],
            "ping_pong_intervals": ping_pong_intervals,
        },
        "exact_results": {
            "invariant_form_signature": signature,
            "central_charpoly": _scalar(central.charpoly().as_expr()),
            "centralizer_dimension": len(centralizer),
            "generated_algebra_rank": generated_rank,
            "ping_pong_margins": ping_pong_margins,
        },
        "checks": checks,
        "references": {
            "proof_note": "docs/DGK_A5_COUNTEREXAMPLE.md",
            "verification_contract": "docs/DGK_A5_VERIFICATION.md",
            "primary_source": "https://arxiv.org/pdf/1704.08711",
        },
    }


def verify_certificate(certificate: dict[str, Any]) -> list[str]:
    """Recompute a parsed certificate and return all integrity failures."""

    errors: list[str] = []
    try:
        expected = build_certificate(certificate["exact_inputs"])
    except (KeyError, TypeError, ValueError, ZeroDivisionError, sp.SympifyError) as error:
        return [f"could not recompute exact inputs: {error}"]

    failed_checks = [name for name, passed in expected["checks"].items() if not passed]
    if failed_checks:
        errors.append("recomputed checks failed: " + ", ".join(failed_checks))
    if certificate != expected:
        errors.append("recorded certificate differs from exact recomputation")
    return errors


def dumps_certificate(certificate: dict[str, Any] | None = None) -> str:
    """Serialize a certificate canonically for hashing and replay."""

    if certificate is None:
        certificate = build_certificate()
    return json.dumps(certificate, indent=2, sort_keys=True) + "\n"
