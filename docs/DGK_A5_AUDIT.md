# Audit record for the DGK Question A.5 counterexample

This record separates the exact finite checks from the global mathematical
argument.  It is not a substitute for expert review.

## Primary-source scope

The construction was checked against the current arXiv version of
Danciger--Gueritaud--Kassel, *Convex cocompact actions in real projective
geometry*:

- Proposition 1.7(1), pages 6--7: odd-dimensional Hitchin representations are
  strongly convex cocompact;
- Theorem 1.16(D)--(E) and Remark 1.17, pages 9--10: deformation stability and
  stabilization in a larger projective space;
- Example 4.6, page 26: the radial cone construction and its full orbital
  limit set;
- the Appendix A standing premise and Question A.5, pages 79--80: the fixed
  group must already be convex cocompact in the same `PGL(V)`.

The last point invalidated an earlier `F_2 x Z` shortcut.  The final proof uses
an eligible closed-surface-times-`Z` group in `PGL(6,R)`.

## Independent proof attacks

Three independent hostile passes separately checked:

1. the same-`PGL(6)` marking and the distinction between the eligible inclusion
   and the bad marked representation;
2. the local projective-lift equation, persistent `5+1` spectral splitting,
   scalar-commutant rank argument, and determinant-one normalization;
3. cone-lift signs, relative closedness and compactness of the joined core;
4. faithfulness and discreteness throughout the full neighborhood;
5. the radial-cone/full-orbital-limit argument and the `PD_4` versus `PD_2`
   contradiction.

The reviews found no fatal gap.  They did require four repairs now present in
the proof note: an eligible closed-surface group, an explicit cone-sign
argument, normalized radial coordinates for compactness, and a maximal-rank
proof of the persistent scalar commutant.

## Exact replay

The checked-in JSON contains all rational seed matrices, action and basis
conventions, invariant form, central scale, and ping-pong domains.  Its verifier
recomputes the conjugate generator, symmetric fourth powers, interval images
and strict margins, invariant-form equations, central spectrum and
commutation, simultaneous centralizer, and generated-algebra rank.  Tests also
alter inputs deliberately and require verification to fail.

The decisive convex-geometric and Poincare-duality steps remain a written
proof, not a formal proof-assistant certificate.

## Bibliographic status

A targeted exact-phrase search and review of 67 citing papers through
2026-07-22 found no posted resolution of Question A.5.  A July 2026 preprint by
Blayac--Marquis studies the same binary-quartic representation but not the
central-`Z`, extra-line, full-neighborhood construction here.  This is negative
bibliographic evidence, not a novelty guarantee.
