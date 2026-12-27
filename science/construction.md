# One readout for the displacement and the register

[Model](model.md) · [Converse](converse.md) · [Precision](precision.md) · [Science](README.md)

The receiver measures the signed offset of the packet from its cell centre. The **cell number stays coherent**. Its Fourier transform carries the register in separated angular sectors. Loss blurs the angle, but any shift smaller than the margin leaves the logical amplitudes intact.

The separation of packet sites from a shared sensing coordinate follows [Bai et al.](https://arxiv.org/abs/2610.39208). The grid and coherent extraction draw on [Gottesman, Kitaev and Preskill](https://arxiv.org/abs/quant-ph/0008040) and the [subsystem decomposition of Shaw, Doherty and Grimsmo](https://arxiv.org/abs/2210.14919).

## Bounds for the same instrument

Fix $`c>0`$, $`\lambda=c/N`$, $`\eta=1-\lambda`$ and $`a=6`$. Set

```math
b=2N-4a^2D^2-1,\qquad v_c=2c+\tfrac12.
```

Take $`N`$ sufficiently large with $`b\ge N`$ and $`\eta\ge 1/2`$. Both hold eventually along every sequence $`D=o(\sqrt N)`$. Write

```math
\Delta=2\sqrt2\left(e^{-b/16}+e^{-N/(8c)}\right).
```

For every input and $`|u|\le1`$, the mean squared error satisfies

```math
\mathbb E(\hat u-u)^2\le \frac{\eta}{4b}+\frac{\lambda}{2}+4\Delta.
```

After forgetting the estimate, the worst-case logical half-diamond error satisfies

```math
\varepsilon\le 2\exp\!\left(-\frac{\pi^2 N}{8a^2c v_c D^2}\right)+\Delta.
```

Thus the leading risk is at most $`(1/8+c/2+o(1))/N`$ throughout that regime. [Precision](precision.md) proves the matching lower bound.

## Encode a register in the site amplitudes

Represent $`\ell^2(\mathbb Z)`$ on the circle with measure $`d\theta/(2\pi)`$ using

```math
F(\theta)=\sum_{j\in\mathbb Z}\alpha_j e^{-ij\theta}.
```

Map logical basis state $`k\in\{0,\ldots,D-1\}`$ to $`H(\theta-\theta_k)`$, with $`\theta_k=2\pi k/D`$. On the centred period set

```math
H(\theta)=\sqrt{8D}\cos(2D\theta)
\quad\text{for } |\theta|\le\frac{\pi}{4D}
```

and set it to zero elsewhere. The endpoint values vanish, so the weak derivative has no boundary masses. Integrating the squared cosine and sine gives $`\|H\|_2^2=1`$ and $`\|H'\|_2^2=4D^2`$. The translates and their derivatives have disjoint supports across sectors. Hence every normalized superposition obeys

```math
\sum_j|\alpha_j|^2=1,\qquad
\sum_j j^2|\alpha_j|^2=4D^2.
```

A site phase $`e^{ij\xi}`$ changes $`F(\theta)`$ to $`F(\theta-\xi)`$. Split the circle unitarily into sector $`k`$ and offset $`t\in[-\pi/D,\pi/D)`$ by evaluating at $`\theta_k+t`$ modulo $`2\pi`$, retaining measure $`dt/(2\pi)`$. If $`|\xi|\le\pi/(2D)`$, the shifted supports fit inside their original sectors. For logical amplitudes $`z_k`$ the result in sector $`k`$ is exactly

```math
z_k H(t-\xi).
```

Discarding the common offset therefore recovers the register, including any entanglement with a reference.

## Put the sites in one oscillator

Start from the real Gaussian

```math
g_b(x)=(2b/\pi)^{1/4}e^{-b x^2}.
```

Its position and momentum variances are $`1/(4b)`$ and $`b`$. Choose a fixed smooth even cutoff $`0\le\chi\le1`$, equal to one for $`|x|\le1/4`$ and zero for $`|x|\ge1/2`$. Normalize $`h=\chi g_b/\|\chi g_b\|_2`$. The transmitted wavefunction is

```math
\psi(x)=\sum_j\alpha_j h(x-aj).
```

The packets are orthonormal. Their derivatives also have disjoint supports. The Gaussian tail beyond $`1/4`$ has probability at most $`2e^{-b/8}`$, so

```math
\|h-g_b\|_2\le 2\sqrt2 e^{-b/16}.
```

Differentiating the cutoff product changes the squared derivative norm from $`b`$ by $`O((1+b^2)e^{-b/8})`$. Indeed, $`g_b'=-2bxg_b`$, the changed terms lie in the same Gaussian tail before normalization, and the squared normalization factor differs from one by $`O(e^{-b/8})`$.

Evenness and the site moment give

```math
\begin{aligned}
\langle X^2\rangle&=4a^2D^2+\|xh\|_2^2,\\
\langle P^2\rangle&=\|h'\|_2^2=b+o(1).
\end{aligned}
```

Disjointness and the finite site second moment ensure that the series for $`\psi`$ converges in the energy form norm. Since $`\|xh\|_2^2\le1/4`$, the mean photon number is at most $`N-7/8+o(1)\lt N`$ uniformly. Linearity extends the bound to mixed inputs. The infinite comb uses no photon-number cutoff. Only the oscillator travels through the channel.

## Decode at the receiver

1. Split the received position $`y`$ coherently into a cell number $`j`$ and residual $`r`$. With $`L=a\sqrt\eta`$, this unitary sends a wavefunction $`f`$ to $`f(Lj+r)`$ on $`\mathbb Z\times[-L/2,L/2)`$ with counting and Lebesgue measures.
2. Measure the residual position alone and report $`\hat u=\max(-1,\min(1,r))`$.
3. Fourier transform the cell register, split it into sector and offset as above, and trace out the offset. Return the quantum sector register without measuring it.

The operations on the two factors commute. The register decoder can therefore run independently of the estimate. This deterministic instrument uses fresh endpoint workspace, with no access to the environment, no intermediate record and no postselection.

## Control all cell boundaries at once

Let $`\Phi_{f,u}`$ be the two-mode state obtained from a packet $`f`$ centred at zero and vacuum by the loss beam splitter and displacement of the received position by $`u`$. Call the received coordinate $`r`$ and the lost mode $`E`$. Embed the decoded residual interval in the full real line by zero extension. Compare the actual split output, including the lost mode, with the isometry

```math
W_f|j\rangle=|j\rangle\otimes
e^{i a\sqrt\lambda j P_E}\Phi_{f,u}.
```

The phase translates the lost position by $`-a\sqrt\lambda j`$. The explicit site factor makes $`W_f`$ an isometry for every normalized $`f`$.

First take $`f=h`$. In the **input** vacuum wavefunction separate the region $`|X_v|\le1/(2\sqrt\lambda)`$ from its complement. On this region every translated packet has received coordinate $`Lj+r`$ with

```math
|r|=|\sqrt\eta x+\sqrt\lambda X_v+u|
\le 2\lt 3\sqrt\eta=L/2.
```

Here $`x`$ is measured from the input site centre. The beam splitter translates the two output centres by $`Lj`$ and $`-a\sqrt\lambda j`$. Thus the actual and comparison maps agree on this entire part of the vacuum for every site simultaneously.

The complementary vacuum vector has norm at most $`\sqrt2 e^{-N/(8c)}`$ since vacuum position has variance $`1/2`$. On that vector both maps have operator norm equal to its norm. For the actual map this follows from orthonormal packets and unitary evolution. For the comparison it follows from the explicit site factor. The difference therefore costs at most twice this norm, independently of how many sites occur in a superposition.

Finally $`\|W_h-W_{g_b}\|=\|h-g_b\|_2`$ by the same site orthogonality. The full operator norm difference from $`W_{g_b}`$ is at most $`\Delta`$. This replacement is made only in the comparison map. Tensoring with an arbitrary reference preserves the norm bound. Pure-state trace distance is bounded by vector distance, so purification and contraction give half-diamond distance at most $`\Delta`$ after any common decoding steps.

## Read off the two errors

**Displacement.** In $`W_{g_b}`$, tracing the site removes cross terms and translations of the lost mode leave the residual marginal unchanged. Its position has mean $`u`$ and variance $`\eta/(4b)+\lambda/2`$. Clipping can only reduce squared error on the signal interval. Clipped loss lies in $`[0,4]`$, so the comparison adds at most $`4\Delta`$ to its expectation.

**Register.** Forgetting the measurement and discarding the residual gives the same register marginal as tracing out that coordinate directly. In the momentum representation of the lost mode, the controlled translations in $`W_{g_b}`$ apply the site phase $`e^{ij\xi}`$ with $`\xi=a\sqrt\lambda P_E`$. Tracing out both modes averages these phases with the momentum law of $`\Phi_{g_b,u}`$. This centred Gaussian has variance

```math
\lambda b+\eta/2\le v_c,
```

independent of the signal and the logical state. The safe phases recover the identity exactly. On the remaining phases the half-diamond error is at most one, so convexity bounds the comparison error by

```math
\Pr\!\left(|\xi|>\frac{\pi}{2D}\right)
\le 2e^{-\pi^2N/(8a^2c v_c D^2)}.
```

Adding $`\Delta`$ proves the stated unconditional memory bound. The vacuum split and the phase average are proof devices only. No run is flagged or discarded.
