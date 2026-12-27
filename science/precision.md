# The cost of storing information during sensing

[Model](model.md) · [Code](construction.md) · [Memory lower bound](converse.md) · [Science](README.md)

Resolving a position shift benefits from a large momentum variance. Reliable storage requires position spread. We quantify both effects under a single photon budget.

## A global benchmark for one observation

Let $`\mathcal R`$ be the worst mean-square displacement error. Feed the encoder the maximally mixed logical state and write $`x_2`$ for the resulting position second moment. The momentum variance is at most $`v=2N+1-x_2`$, positive by the uncertainty relation. Put

```math
s(v)=\frac{\eta}{4v}+\frac{\lambda}{2}.
```

Then even a biased estimator satisfies

```math
\mathcal R\ge\frac{s(v)}{1+\pi^2 s(v)} .
```

**Derivative bound.** We use the force-sensing purification argument of [Latune et al., Eqs. (9)–(12)](https://arxiv.org/pdf/1210.3316#page=3), exchanging quadratures and measuring the net output shift. Purify the encoded state and the loss channel. Translating the discarded port by $`a u`$ leaves every accessible probability unchanged. The joint generator pulled back through the beam splitter is

```math
(\sqrt\eta-a\sqrt\lambda)P
 +(\sqrt\lambda+a\sqrt\eta)P_V .
```

Here $`a`$ is a free real slope and $`V`$ labels the vacuum. Finite energy gives norm differentiability. The squared norm of the derivative perpendicular to the state is the generator variance. Bound this variance by the sum of two independent terms and minimize over the slope to get

```math
\begin{aligned}
&\min_a\left[v(\sqrt\eta-a\sqrt\lambda)^2
 +\tfrac12(\sqrt\lambda+a\sqrt\eta)^2\right]\\
&\hspace{1cm}=\frac{1}{\eta/v+2\lambda}.
\end{aligned}
```

Any finite grouping of measurement outcomes has Fisher information at most four times this bound. Indeed, for an effect $`M_i`$, a purified vector $`\psi`$ and its perpendicular derivative $`d`$, Cauchy–Schwarz gives

```math
|p_i'|^2\le 4p_i\langle d|M_i|d\rangle .
```

Divide by $`p_i`$ on its positive set and sum. Zero probability gives zero first derivative.

**From slope to risk.** Use the prior $`w(u)=\cos^2(\pi u/2)`$ on the signal interval. It integrates to one, vanishes at both endpoints and has Fisher information $`\pi^2`$. For grouped estimates $`v_i`$, integration by parts gives

```math
\sum_i\int_{-1}^1 (v_i-u)(wp_i)'\,du=1.
```

Cauchy–Schwarz with weights $`wp_i`$ bounds one by the prior mean-square error times $`\pi^2+1/s(v)`$. The cross term vanishes because the derivatives of the probabilities sum to zero. This is the van Trees argument. Clipping to the interval reduces loss, and quantizing on finer grids changes the clipped loss uniformly by a vanishing amount. This proves the bound for arbitrary instruments, since the worst risk dominates the prior average.

Let $`R_0(N)`$ denote the infimum without a storage task. Use $`v\le 2N+1`$ for the lower bound. A squeezed vacuum with momentum variance

```math
v_* = N+\tfrac12+\sqrt{N(N+1)}
```

has mean photon number $`N`$. Direct position readout after the channel has risk $`s(v_*)`$. The two bounds give

```math
R_0(N)=\frac{1/8+c/2}{N}+O_c(N^{-2}).
```

The term $`c/2`$ comes from vacuum noise. The factor $`1/8`$ uses $`[X,P]=i`$ and one observation.

## Why a reliable register needs position spread

We prove $`x_2\ge\beta D^2`$ for a universal $`\beta>0`$ when $`D\ge2`$, $`\eta\ge1/2`$ and $`\varepsilon\le1/256`$. Only the momentum marginal of the [environment measurement](converse.md) is needed.

Write the purified encoded state in input momentum as a vector-valued function $`\Psi(p)`$ on the reference and encoder environment $`RF`$. Plancherel gives

```math
\int \|\Psi(p)\|^2dp=1,\qquad
\int \|\Psi'(p)\|^2dp=x_2 .
```

The observed scaled momentum $`z`$ has conditional state density

```math
\sigma(z)=\int h(z-p)|\Psi(p)\rangle
                       \langle\Psi(p)|\,dp .
```

Indeed the additive noise has density $`h`$ given by the law of $`(Z+\sqrt\lambda P_V)/\sqrt\eta`$ in the notation of the converse. Its supremum is at most $`H=\|\widehat g\|_\infty^2`$ by scaling and Gaussian convolution. Its second moment is at most $`2\|g'\|_2^2+1`$. Choose a fixed $`L`$ with $`L^2\ge8(2\|g'\|_2^2+1)`$. The noise lies outside $`[-L,L]`$ with probability at most $`1/8`$.

For each outcome $`z`$, divide $`[z-L,z+L]`$ into $`k=\lfloor D/2\rfloor`$ equal intervals. Project onto the span of the vector averages of $`\Psi`$ on those intervals. This projection $`\Pi_z`$ has rank at most $`k`$. It is measurable by applying the support-projection argument in the converse to the sum of the outer products of the averages. The integrated missed probability obeys

```math
\int \mathrm{Tr}[(I-\Pi_z)\sigma(z)]\,dz
\le \frac18+\frac{8HL^3}{\pi^2 k^2}x_2 .
```

To see this, charge the noise tail first. On an interval of length $`l=2L/k`$ the projection error is no larger than the error of approximating the vector by its interval average. The integral of the squared error of that approximation is bounded by $`(l/\pi)^2`$ times the integral of the squared derivative. Expand each component in the Neumann cosine basis and remove the constant to obtain this inequality. Use $`h\le H`$ and integrate over $`z`$. Each momentum belongs to windows of total length $`2L`$.

The product of the reference marginal with the conditional encoder environment accepts these projections with integrated probability at most $`k/D`$. Decoupling bounds the actual acceptance by $`k/D+2\sqrt\varepsilon\le5/8`$. Thus the missed probability is at least $`3/8`$. Combining the inequalities and using $`k\ge D/3`$ yields

```math
x_2\ge\frac{\pi^2 D^2}{288HL^3}.
```

This proof allows mixed encoders. Dropping the encoder environment before taking the vector averages could destroy the dimension estimate.

## The second-order price

Take $`D\to\infty`$, $`D=o(\sqrt N)`$ and vanishing logical error. Since $`s`$ decreases with $`v`$, the global lower bound applies with $`v`$ replaced by $`2N+1-\beta D^2`$. This keeps $`s=O_c(1/N)`$. Using the tangent bound for the reciprocal at $`2N`$ gives

```math
\mathcal R\ge\frac{1/8+c/2}{N}
  +\frac{\beta D^2}{16N^2}-O_c(N^{-2}).
```

The [code](construction.md) uses momentum variance $`2N-144D^2-1`$ before the exponentially small packet correction. Its risk satisfies

```math
\mathcal R\le\frac{1/8+c/2}{N}
  +O_c(D^2/N^2).
```

Consequently every reliable sequence pays at least order $`D^2/N^2`$ above $`R_0(N)`$. The code attaining the memory exponent pays at most that order. The coefficient remains open. For bounded $`D`$ the remainder can mask the effect, so we claim only leading-order precision there.
