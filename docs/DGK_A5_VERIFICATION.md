# Verification contract for a proposed negative answer to DGK Question A.5

The proposed example uses the group

\[
\Gamma=F_2\times\mathbb Z
\]

and the block representation from Danciger--Gueritaud--Kassel, Example 4.6,
on `V = W + L` with `dim(W)=3` and `dim(L)=1`.  The `F_2` factor is a
noncocompact convex-cocompact Fuchsian Schottky group on `W`; the central
generator acts projectively as `diag(I_W, 2)`.

The observation under audit is that this representation is not only naively
convex cocompact and not convex cocompact (as Example 4.6 states), but is an
interior point of the naively convex-cocompact locus.  If correct, it answers
Appendix Question A.5 negatively.

No claim is made until all of the following have passed.

1. **Primary-source scope.** Check the definitions, Example 4.6, and Question
   A.5 in the current paper, and search for a later resolution.
2. **Local representation lemma.** For every representation near the block
   point, prove that the central generator forces an invariant `3+1` splitting;
   the induced `F_2` representation on the 3-plane remains faithful, discrete,
   strongly convex cocompact, and absolutely irreducible; and the central
   generator is scalar on that 3-plane.  Projective commutation and lift signs
   must be handled explicitly.
3. **Naive convex-cocompactness.** Construct the invariant joined domain and a
   relatively closed convex subset with compact quotient for every nearby
   representation.  Prove faithfulness and discreteness of the full
   `F_2 x Z` image.
4. **Failure of convex cocompactness at the base point.** Use Example 4.6 only
   after checking that the chosen `F_2` group is convex cocompact but not a
   cocompact lattice.
5. **Exact witness.** Give rational matrices, verify the Schottky ping-pong
   inequalities, the Lorentz form, the `3+1` spectrum, central commutation,
   absolute irreducibility, and faithfulness ingredients exactly.
6. **Independent review.** At least two independent audits must try to break the
   local lemma and the joined-domain compactness argument.  A fresh-eyes pass
   must then review the final note.

The exact matrix checks support the proof but do not replace the open-neighborhood
argument.  A failure of any quantifier above rejects the candidate.
