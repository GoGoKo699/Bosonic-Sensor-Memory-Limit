# Reproduce the numerical checks

[Home](../README.md) · [Construction](../science/construction.md) · [Converse](../science/converse.md) · [Expected JSON](expected/results.json)

Run [the CPU suite](run_all.py) from the repository root. It requires Python 3, NumPy and SciPy. The tested versions are Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0.

```sh
python3 verification/run_all.py
```

The script uses no random draws or network access. It tests the unrounded values, prints a rounded JSON summary and compares it with the saved results. A failed check exits with an error.

## What is checked

- **Beam splitter.** For a displaced first excited state and vacuum, midpoint sums on $`[-10,10]^2`$ evaluate the translated two-port wavefunction overlap. A separate midpoint sum handles the shift amplitude on $`[-1,1]`$. The prediction uses the analytic Weyl characteristic and adaptive integration of the normalized bump autocorrelation from the converse. Over four probes, the maximum absolute discrepancy drops from about $`7.63\times10^{-6}`$ to below $`2\times10^{-11}`$.
- **Coherent recovery.** Fourier synthesis and analysis keep a two-level reference entangled with the register. At zero phase and both safe endpoints $`\pm\pi/(2D)`$, the reduced state recovers the input. At $`\pm\pi/D`$ the packet centre reaches a sector boundary. The two halves have disjoint offsets, so the expected state mixes the input and its cyclic neighbour equally. All these Frobenius errors stay below $`10^{-11}`$. An off-grid interior phase meets that tolerance on the finest grid. The separate error in $`\mathbb E[j^2]/D^2`$ relative to the target value 4 decreases more slowly, reaching 0.012429 in absolute value.

## A finite example

With $`N=3072`$, $`D=3`$, $`c=1`$ and $`a=6`$, the construction gives $`b=4847`$ and the following upper bounds.

| Quantity | Upper bound |
| --- | ---: |
| Mean photon number | 3071.25 |
| Worst-case mean squared error | 0.000214321923 |
| Worst-case logical half-diamond error | 0.018578015 |

For an explicit cutoff, taper linearly from one to zero over $`5/16\le |x|\le7/16`$ and convolve with a smooth even probability density supported on $`[-1/16,1/16]`$. The slope stays bounded by 8. With $`s=\sqrt2 e^{-b/16}`$, the Gaussian tail norm beyond $`1/4`$ is at most $`s`$. The normalized cutoff packet therefore satisfies

```math
\|h'\|_2^2\le\frac{(\sqrt b+8s)^2}{1-s^2}\le b+1/4.
```

The script checks this inequality and evaluates both error formulas. It also integrates the clipped Gaussian comparison risk at $`u=-1,0,1`$, obtaining half, all and half of the unclipped variance.

These are finite checks of identities and bounds. The uniform channel statements and asymptotic limits rely on the [proofs](../science/README.md).

## Two-axis information and interval correction

Run `python3 verification/check_joint.py` separately from the scalar suite. The [script](check_joint.py) minimizes the two-port derivative bound numerically over the fraction of the shift assigned to the input signal. It checks the [joint result](../science/joint.md) for two budgets, five loss constants and both endpoints of the optimization. The product of the optimized trace bound with $`w_*`$ should equal two within relative tolerance $`2\times10^{-9}`$.

It also integrates the change in Gaussian risk directly over twelve standard deviations on each side, before projection, for $`w=10^{-6}`$ and shifts $`0,0.45,0.5`$. Dividing the change by $`w^2`$ gives about $`-34.92147561`$ in all three cases, within $`10^{-7}`$ of the interior formula for this choice of padding. These finite checks do not prove optimality, the Gaussian approximation or the uniform error estimates.
