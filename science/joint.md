# How much information can one readout get about two shifts?

[Scalar benchmark](precision.md) · [Modular construction](https://github.com/GoGoKo699/Bosonic-Displacement-Area/blob/20cfeb398df9a4bd8c5370e5198fbca2c9e929a5/science/loss.md) · [Comparisons](../references/RELATED_WORK.md) · [Checks](../verification/README.md)

At vacuum loss $`1/N`$, one qubit can stay in the sensor while it estimates **both** shifts with optimal summed mean-square error

```math
\frac{2}{N}-\frac{8\pi^2}{N^2}+o(N^{-2}).
```

The lower bound holds even if the receiver may forget the qubit. A single measurement has to learn two conjugate parameters from the same state. Bounding its two Fisher informations together closes a gap left by separate one-axis arguments.

## Experiment and result

Keep the [one-mode model](model.md) with a mean of at most $`N`$ photons for every input, no bypass and a qubit. Write $`Q=X`$, $`[Q,P]=i`$, $`\lambda=c/N`$, $`s=\sqrt{1-\lambda}`$ for fixed $`c\gt0`$ and sufficiently large $`N`$. After vacuum attenuation the mode undergoes $`D(z)=\exp[i(vQ-uP)]`$ for $`z=(u,v)`$ in the closed square $`[-1/2,1/2]^2`$. A known center can be removed. A single instrument reports both estimates and returns the qubit. Take the worst expected sum of squared errors over shifts and inputs. Evaluate worst logical half-diamond error after discarding the estimates.

Define the two scales

```math
m_*=\min\{N,s^2/\lambda\},\qquad
w_*=(\sqrt{m_*+1}-s\sqrt{m_*})^2.
```

Every instrument satisfies $`\mathcal R\ge 2w_* /(1+4\pi^2w_*)`$. A sequence with exponentially small memory error attains

```math
\mathcal R=2w_*-8\pi^2w_*^2+o(N^{-2}).
```

Thus for $`0\lt c\lt1`$ the leading coefficient of $`N\mathcal R`$ is $`(1+c)^2/2`$, since $`m_*=N`$ eventually. For $`c\ge1`$ it is $`2c`$, since $`m_*=s^2/\lambda`$ and $`w_*=\lambda`$. The transition occurs at the loss in the opening example. These are two-axis claims for a fixed qubit. The [growing-register threshold](model.md#theorem) concerns a single shift.

## Put the unknown displacement in the vacuum port

First consider $`c=1`$. Fix any encoded input. Replace the vacuum at the beam splitter by a coherent state displaced by $`z/\sqrt\lambda`$ and omit the output displacement. The received state is unchanged. The linear transformation sends that shift to $`z`$ at the received port and a displacement at the lost port, which disappears under the partial trace. This [beam-splitter identity](https://arxiv.org/pdf/1810.12335) is a calculation of the same probabilities. The physical receiver gets no extra port.

Pull the estimation measurement back through everything fixed in this description. It becomes a POVM on the one coherent state $`|\alpha\rangle`$ with $`\alpha=(u+iv)/\sqrt{2\lambda}`$. Clip estimates to the square and round to a finite mesh for now. Let $`a`$ be the annihilation operator of that port. At each parameter, up to imaginary phase multiples of the state, the two derivatives are $`d`$ and $`i d`$, with

```math
d=\frac{(a^\dagger-\bar\alpha)|\alpha\rangle}{\sqrt{2\lambda}},
\qquad \|d\|^2=\frac1{2\lambda}.
```

For each effect $`M_j`$ the probability $`p_j`$ obeys

```math
\begin{aligned}
(\partial_u p_j)^2+(\partial_v p_j)^2
 &=4|\langle\alpha|M_j|d\rangle|^2\\
 &\le4p_j\langle d|M_j|d\rangle .
\end{aligned}
```

The two derivatives use the real and imaginary parts of **one** amplitude. Divide by $`p_j`$ on its positive set and sum. Zero probabilities have zero first derivatives. The trace of the classical Fisher matrix is at most $`2/\lambda=2N`$. This argument is independent of the signal energy and works for any fixed signal and ancilla.

As a comparison, applying the [scalar purification bound](precision.md#a-global-benchmark-for-one-observation) separately gives variance scales $`\lambda/2+s^2/(4V_P)`$ and $`\lambda/2+s^2/(4V_Q)`$ with input variances $`V_P+V_Q\le 2N+1`$. Even after charging the energy only once, the resulting leading lower coefficient is $`1+1/2=3/2`$. Indeed the scalar prior bound $`x/(1+4\pi^2x)`$ at $`x=\lambda/2+s^2/(4V)`$ is decreasing and convex in $`V`$, so the minimum sum uses equal variances. That calculation leaves compatibility untested.

## A global bound for biased estimators

Use the product prior with density $`2\cos^2(\pi t)`$ on each centered unit interval. It vanishes at both endpoints, with Fisher information $`4\pi^2`$ per coordinate. Write $`S`$ for the gradient of the log joint density of parameter and outcome, on its positive set. Integration by parts gives

```math
\begin{aligned}
\mathbb E[(\hat z-z)\cdot S]&=2,\\
\mathbb E\|S\|^2&=8\pi^2+\mathbb E\,\mathrm{Tr}\,F(z).
\end{aligned}
```

The cross term vanishes since the probabilities sum to one. Cauchy–Schwarz therefore gives

```math
\mathcal R\ge\frac4{8\pi^2+\sup_z\mathrm{Tr}\,F(z)}.
```

Here $`F(z)`$ denotes the Fisher matrix of the conditional outcome law. The worst risk dominates the average for the chosen input. Mesh rounding changes the clipped loss uniformly by a vanishing amount, so a uniform information bound for finite groupings suffices for every measurement. In particular at $`c=1`$ we get $`2/(N+4\pi^2)`$ without assuming local unbiasedness or neglecting boundary points.

## Where the energy constraint enters

To cover all $`c`$, displace the signal and vacuum inputs by $`A z`$ and $`B z`$, respectively, with $`A,B\ge0`$ and $`sA+\sqrt\lambda B=1`$. Again this generates the same output after discarding the lost port. The energy budget is imposed on the original signal. These artificial translations only differentiate its output probabilities.

Purify the original signal and append vacuum to obtain $`\psi`$. With annihilation operators $`a,b`$ on the two ports put $`L=Aa+Bb`$. In the frame translated back at the evaluation point the state derivatives, up to phase, are

```math
d_u=(L^\dagger-L)\psi/\sqrt2,\qquad
d_v=i(L^\dagger+L)\psi/\sqrt2 .
```

The finite mean photon bound ensures these norm derivatives exist. At that point conjugate the fixed effects by the same translations. The complex probability derivative is

```math
\begin{aligned}
\partial_u p_j+i\partial_v p_j
 &=\langle\psi|M_j|d_u+i d_v\rangle\\
 &\quad+\langle d_u-i d_v|M_j|\psi\rangle .
\end{aligned}
```

Divide by $`\sqrt{p_j}`$ and take the Euclidean norm over positive-probability outcomes. The triangle inequality and effect Cauchy–Schwarz bound the two terms by the norms of $`-\sqrt2 L\psi`$ and $`\sqrt2 L^\dagger\psi`$. Vacuum and the commutator give

```math
\sqrt{\mathrm{Tr}\,F(z)}
\le\sqrt2\left(A\sqrt N+\sqrt{(N+1)A^2+B^2}\right).
```

If $`N\ge s^2/\lambda`$, choose $`A=0`$, $`B=1/\sqrt\lambda`$. Otherwise put $`d=\sqrt{N+1}-s\sqrt N`$ and take

```math
A=\frac{s\sqrt{N+1}-\sqrt N}{d},\qquad
B=\frac{\sqrt{\lambda(N+1)}}{d}.
```

Then $`A\ge0`$, the gain is one, $`(N+1)A^2+B^2=N+1`$ and $`A\sqrt N+\sqrt{N+1}=1/d`$. Either choice gives $`\mathrm{Tr}\,F\le2/w_*`$, proving the claimed lower bound.

## What a single oscillator attains

The [direct construction](https://github.com/GoGoKo699/Bosonic-Displacement-Area/blob/20cfeb398df9a4bd8c5370e5198fbca2c9e929a5/science/loss.md) uses a square grid with period $`\sqrt\pi`$ on each syndrome axis. Its coherent logical factor carries the qubit. Unlike the [one-axis receiver](construction.md), it keeps both original periods and measures both offsets. A symmetric phase in the Zak wavefunction assigns equal energy to the two quadratures. Set

```math
\begin{aligned}
m&=\min\{N-1/N,s^2/\lambda\},\\
\nu&=(\sqrt{m+1}-\sqrt m)^2 .
\end{aligned}
```

For each raw offset the noise variance before wrapping is

```math
\begin{aligned}
w&=\frac{(1+s)^2\nu}{4}
 +\frac{(1-s)^2}{4\nu}+\frac{\lambda}{2}\\
 &=(\sqrt{m+1}-s\sqrt m)^2 .
\end{aligned}
```

The three terms are packet width, site contraction and vacuum noise. Pulling grid harmonics through the beam splitter gives a wrapped normal law up to exponentially small total variation. The extra half-frequency tests control the signs of the two logical Paulis, hence Bell fidelity. The fixed margin $`(\sqrt\pi-1)/2`$ makes wrapping exponentially rare for the entire closed square. In particular the *raw*, unrounded estimate along either axis is exponentially close in total variation to an ordinary $`\mathcal N(t,w)`$ observation. Here $`t`$ denotes the corresponding true shift. This comparison is uniform over all qubit states. Direct clipping suffices for the leading constant.

## Using the known endpoints

The remaining improvement uses the classical bounded normal mean problem studied by [Bickel](https://doi.org/10.1214/aos/1176345646) and [Levit](https://doi.org/10.1137/1125066). Apply the following rule on each axis to the raw residue **before clipping**. Let $`h=w^{1/4}`$, $`D=1+2h`$ and $`b=(1+h)/2`$. Define

```math
f(x)=-\frac{2\pi}{D}\tan\!\left(\frac{\pi x}{D}\right)
\quad (|x|\le b)
```

and continue it constantly beyond each endpoint, using its value there. Report $`x+w f(x)`$ projected onto the centered unit interval. This leaves the returned qubit untouched.

For $`Y\sim\mathcal N(t,w)`$, Gaussian integration by parts evaluates the risk before the final projection as

```math
w+w^2\mathbb E[f(Y)^2+2f'(Y)] .
```

The continuous extension is Lipschitz, so there is no jump term. The bracket equals $`-4\pi^2/D^2`$ inside and is $`O(h^{-2})`$ outside. Uniformly for $`|t|\le1/2`$, the outside probability is at most $`2e^{-h^2/(8w)}`$. Thus each risk is at most $`w-4\pi^2 w^2+o(w^2)`$. Projection can only help and makes the loss bounded, so the total variation comparison transfers this upper bound to the oscillator. Since $`w=w_*+O_c(N^{-3})`$, summing the bounds matches the expansion of the joint lower bound. This establishes two asymptotic terms, leaving the exact finite-budget optimum open.
