# A Negative Answer to DGK Question A.5

The current result is an apparently new negative answer to Question A.5 of
Danciger--Guéritaud--Kassel: the interior of the faithful naively
convex-cocompact locus in a projective representation variety need not consist
of convex-cocompact representations.

The construction uses a closed surface group times `Z` in `PGL(6,R)`, with a
five-dimensional `Sym^4` Fuchsian block and one radial line.

- [Research note (PDF)](output/pdf/dgk-a5-counterexample.pdf)
- [LaTeX source](paper/dgk-a5-counterexample.tex)
- [Expanded proof and audit trail](docs/DGK_A5_COUNTEREXAMPLE.md)

Build the paper with `make paper`. Its finite algebraic fixture can be replayed
exactly:

```shell
uv run pytest -q
uv run python -m dgk_a5 --output artifacts/dgk-a5-exact-fixture.json
uv run python -m dgk_a5 --verify artifacts/dgk-a5-exact-fixture.json
```

The generated JSON checks rational ping-pong margins, the symmetric-power
homomorphism, invariant form, `5+1` central spectrum, scalar simultaneous
centralizer, and full matrix-algebra rank.  It deliberately does not claim to
machine-check the convex-geometric and Poincaré-duality arguments in the proof
note.  Verification recomputes all derived matrices and inequalities from the
JSON seed data and rejects altered or out-of-scope inputs.

## Earlier search direction

This repository began as a search for a counterexample to fixed-mass rigidity
of atoroidal anti-de Sitter 3-manifolds with tachyon singularities.

The computational reduction comes from Danciger's ideal-triangulation model:
an AdS shape over the pseudo-complex numbers splits into an ordered pair of
real solutions of Thurston's gluing equations.  Dehn filling produces a
tachyon when the peripheral rotational holonomy is correct, and its mass is
the remaining peripheral boost holonomy.  We therefore search cusped
hyperbolic 3-manifolds for positive real deformation components on which a
Dehn-filling holonomy coordinate fails to be locally injective.

The intended certificate has four independently checkable layers:

1. exact gluing equations for a named triangulated manifold;
2. an exact real solution and tangent vector;
3. the correct angular and positivity conditions for an AdS triangulation;
4. rank failure of the fixed-mass peripheral holonomy map.

Numerical hits are reconnaissance only.  No candidate is called a
counterexample until all four layers have exact or interval-certified checks.

## Sources

- Jeffrey Danciger, François Guéritaud, and Fanny Kassel, *Convex cocompact
  actions in real projective geometry*, <https://arxiv.org/abs/1704.08711>
- Jeffrey Danciger, *Ideal triangulations and geometric transitions*,
  <https://arxiv.org/abs/1305.5276>
- Barbot et al., *Some open questions on anti-de Sitter geometry*,
  <https://arxiv.org/abs/1205.6103>
