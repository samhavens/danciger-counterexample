# Danciger Counterexample Search

This repository is a reproducible search for a counterexample to fixed-mass
rigidity of atoroidal anti-de Sitter 3-manifolds with tachyon singularities.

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

- Jeffrey Danciger, *Ideal triangulations and geometric transitions*,
  <https://arxiv.org/abs/1305.5276>
- Barbot et al., *Some open questions on anti-de Sitter geometry*,
  <https://arxiv.org/abs/1205.6103>

