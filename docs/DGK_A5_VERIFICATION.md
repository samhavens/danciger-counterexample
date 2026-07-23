# Verification contract for a proposed negative answer to DGK Question A.5

The proposed example uses

\[
\Gamma=\pi_1(S_g)\times\mathbb Z
\]

for a closed hyperbolic surface `S_g`. Put `E = Sym^4(R^2)` and
`V = E + L`, so `dim(V)=6`. For a uniform Fuchsian representation `j`, the
candidate is

```
rho(g, z^n) = [diag(Sym^4(j(g)), 2^n)].
```

The central generator therefore acts projectively as `diag(I_E, 2)`. The
observation under audit is that this representation is naively convex
cocompact, is not convex cocompact, and is an interior point of the naively
convex-cocompact locus. If correct, it answers Appendix Question A.5
negatively.

The tempting `F_2 x Z` version is ineligible: the preamble to Appendix A fixes
a group which already has a convex-cocompact realization in the same
`PGL(V)`. The closed-surface version repairs this. Its standard 3-dimensional
Fuchsian-times-scaling representation is convex cocompact in `PGL(4)` by
Example 4.6, and Theorem 1.16(E) stabilizes it to `PGL(6)`.

No claim is made until all of the following have passed.

1. **Primary-source scope.** Check the Appendix standing premise, the
   definitions, Proposition 1.7, Theorem 1.16(E), Example 4.6, and Question
   A.5 in the current paper, and search for a later resolution.
2. **Local representation lemma.** For every representation near the block
   point, prove that the central generator forces an invariant `5+1` splitting;
   the induced surface representation on the 5-plane remains faithful,
   discrete, strongly convex cocompact, and absolutely irreducible; and the
   central generator is scalar on that 5-plane. Projective commutation and lift
   signs must be handled explicitly.
3. **Naive convex-cocompactness.** Construct the invariant joined domain and a
   relatively closed convex subset with compact quotient for every nearby
   representation. Prove faithfulness and discreteness of the full
   `pi_1(S_g) x Z` image.
4. **Failure of convex cocompactness at the base point.** Prove that convex
   cocompactness would make the surface group divide a 4-dimensional properly
   convex domain, and rule this out by the Poincare-duality-dimension
   contradiction `PD(2) != PD(4)`.
5. **Exact witness.** Give rational matrices, verify the Schottky ping-pong
   inequalities, an invariant form, the `5+1` spectrum, central commutation,
   absolute irreducibility, and faithfulness ingredients exactly.
6. **Independent review.** At least two independent audits must try to break the
   local lemma and the joined-domain compactness argument. A fresh-eyes pass
   must then review the final note.

The exact matrix fixture uses a rational rank-two Schottky subgroup. Doubling
its compact convex core places it inside a uniform closed-surface lattice; the
fixture therefore certifies the scalar-commutant calculation on a concrete
subgroup of a permissible `j(pi_1(S_g))`. These checks support the proof but do
not replace the open-neighborhood argument. A failure of any quantifier above
rejects the candidate.
