# A lower bound on the memory error

[Model](model.md) · [Construction](construction.md) · [Precision](precision.md) · [Science](README.md)

Let $`\lambda=c/N`$ and $`\eta=1-\lambda\ge 1/2`$, with $`c\gt 0`$. For any logical dimension $`D\ge 2`$, any encoder into one oscillator, and any common decoder, the worst-case logical half-diamond error satisfies

```math
\varepsilon \ge b_0 \exp\!\left(-b_1\frac{N}{D^2}\right).
```

Here $`b_0\gt 0`$ is universal and $`b_1\gt 0`$ depends only on $`c`$. We give explicit choices below. The bound requires neither an energy constraint nor an estimate of the displacement. In particular, vanishing error requires $`D=o(\sqrt N)`$.

The proof uses two measurements. The environment can measure position with noise of order $`\sqrt N`$ and momentum with noise of constant order. A second measurement resolves position on the scale of $`D`$. A rank argument shows that its outcomes and the discarded encoder system together reveal correlations with the logical reference. We transfer that obstruction to the environment by bounding the cost of a signed convolution.

## 1. Decoupling for one averaged channel

Write $`\mathcal L_u`$ for the logical channel after discarding the estimate. The error convention is

```math
\varepsilon=\sup_{|u|\le 1}
  \tfrac12\|\mathcal L_u-\mathrm{id}_D\|_\diamond .
```

Choose the real even function $`g(u)`$ proportional to $`\exp[-1/(1-u^2)]`$ for $`|u|\lt 1`$, zero elsewhere, normalized to $`\|g\|_2=1`$. Average the physical displacement with density $`g^2`$. The decoder is fixed, so the averaged logical channel has half-diamond error at most $`\varepsilon`$ by convexity.

Start with a maximally entangled state $`|\Phi\rangle`$ on the logical input and a reference $`R`$. Dilate the completely positive trace-preserving encoder to an isometry with outputs the input oscillator and a purifying system $`F`$. Denote the resulting pure state by $`|\Psi\rangle`$. One can take $`F`$ separable by restricting it to the Schmidt support of this vector across the cut between $`F`$ and the other systems. Only the oscillator is transmitted. Keep $`F`$ in the environment throughout, even if the encoder discards a large system.

Mix the oscillator with vacuum $`V`$ on a beam splitter, obtaining the transmitted port $`B`$ and the lost port $`E`$. For either quadrature $`Q=X,P`$, take

```math
\begin{aligned}
Q_B&=\sqrt\eta\,Q+\sqrt\lambda\,Q_V,\\
Q_E&=-\sqrt\lambda\,Q+\sqrt\eta\,Q_V .
\end{aligned}
```

Dilate the random shift by introducing a register $`G=L^2(\mathbb R)`$. In the position representation of $`G`$ the isometry acts on the transmitted port by

```math
\psi\longmapsto
  \big[u\mapsto g(u)e^{-iuP_B}\psi\big].
```

Let $`\omega`$ be the state on $`RFEG`$ after tracing out the transmitted port. We claim that, with $`\pi_R=I_R/D`$,

```math
\tfrac12\|\omega-\pi_R\otimes\omega_{FEG}\|_1
  \le 2\sqrt\varepsilon .
```

To see this, dilate the decoder too. In the final pure state, a projection onto $`|\Phi\rangle`$ on the reference and decoded logical output succeeds with probability at least $`1-\varepsilon`$, by the trace distance bound for this input. The normalized projected vector is a product of $`|\Phi\rangle`$ with a vector on the remaining systems. Its trace distance from the final pure state is at most $`\sqrt\varepsilon`$. Tracing down to $`RFEG`$ gives the same bound to a product $`\pi_R\otimes\sigma_{FEG}`$. Tracing out $`R`$ bounds the distance from $`\sigma_{FEG}`$ to $`\omega_{FEG}`$. The triangle inequality proves the claim. A zero success probability entails $`\varepsilon=1`$, when the claim is automatic.

## 2. What the environment can measure

Use the wavefunction Fourier convention

```math
\widehat g(q)=\frac{1}{\sqrt{2\pi}}
  \int e^{iqu}g(u)\,du .
```

Measure $`G`$ in this Fourier representation with result $`q`$, and measure $`X_E`$ jointly with it. Report

```math
y=-X_E/\sqrt\lambda,\qquad z=q/\sqrt\eta .
```

The Kraus amplitude for $`q`$ is $`\widehat g(q-P_B)`$. Thus the measured pair has the same statistics as $`-X_E/\sqrt\lambda`$ and $`(P_B+Z)/\sqrt\eta`$ before the random shift. Here $`Z`$ is independent with density $`|\widehat g|^2`$. These two port observables commute. The characteristic function of $`Z`$ is

```math
A(s)=\int g(v)g(v+s)\,dv .
```

It is smooth, supported on $`[-2,2]`$, and positive for $`|s|\lt 2`$.

Let $`M`$ denote the induced measurement on the input oscillator. For any measurement use the characteristic operator convention

```math
\widetilde M(t,s)=\int e^{i(ty+sz)}M(dy\,dz).
```

Substitute the beam splitter formulas into the commuting observables. Their linear combination has input part $`tX+sP`$ and vacuum part

```math
-t\sqrt{\eta/\lambda}\,X_V
  +s\sqrt{\lambda/\eta}\,P_V .
```

The two parts act on different modes. The vacuum characteristic function for $`[X,P]=i`$ therefore gives

```math
\begin{aligned}
\widetilde M(t,s)&=m(t,s)e^{i(tX+sP)},\\
m(t,s)&=A(s/\sqrt\eta)
  e^{-\eta t^2/(4\lambda)-\lambda s^2/(4\eta)} .
\end{aligned}
```

For any input measurement $`J`$, write $`\rho_J`$ for its unnormalized conditional state measure on $`RF`$ in $`|\Psi\rangle`$. For an outcome set $`S`$ this means

```math
\rho_J(S)=\mathrm{Tr}_{\mathrm{osc}}
  [(I_{RF}\otimes J(S))|\Psi\rangle\langle\Psi|].
```

Define the correlation measure

```math
\Delta_J=\rho_J-\pi_R\otimes\mathrm{Tr}_R\rho_J .
```

Write $`\|\Delta_J\|_{\mathrm{var}}`$ for its trace norm variation. This is the supremum over finite measurable partitions of the sum of the trace norms on their parts. For a measure with density it equals the integral of the trace norm of the density. For $`M`$ this conditional state is exactly the one from measuring $`EG`$ and keeping $`RF`$. Applying trace distance contraction to each finite partition of the outcomes yields

```math
\tfrac12\|\Delta_M\|_{\mathrm{var}}\le 2\sqrt\varepsilon .
```

## 3. A second measurement with a low-rank approximation

Take $`h(v)=2g(4v)`$ and let $`Z_1,Z_2`$ be independent with density $`|\widehat h|^2`$. Their common characteristic function and second moment are

```math
\chi(r)=A(4r),\qquad
\mu=\|h'\|_2^2 .
```

In particular $`\chi`$ is smooth and supported on $`[-1/2,1/2]`$. Set

```math
\delta=\min\{1,1/(24\mu)\},\qquad w=\delta D .
```

Define $`W(y,z)=e^{i(zX-yP)}`$. Start with the vacuum of the canonical pair $`X/\sqrt w,\sqrt w P`$. Displace it by $`W(wZ_1,Z_2)`$ and average to obtain a density operator $`T`$. Use $`T`$ as the seed of the phase-space measurement

```math
J_T(dy\,dz)=W(y,z)T W(y,z)^\dagger
  \frac{dy\,dz}{2\pi}.
```

For any positive trace-class seed $`S`$, the total effect of this formula is $`(\mathrm{Tr}\,S)I`$. Its characteristic operator is

```math
\widetilde J_S(t,s)=
  \mathrm{Tr}\!\left(S e^{-i(tX+sP)}\right)e^{i(tX+sP)} .
```

For a direct verification first take a rank-one seed with Schwartz wavefunction $`f`$. In the position representation the displaced wavefunction is $`e^{iz(x-y/2)}f(x-y)`$. Fourier integration in $`z`$ sets the second kernel coordinate to $`x+s`$. Integration in $`y`$ then gives the factor $`e^{it(x+s/2)}`$ times

```math
\int e^{-it(r+s/2)}f(r)\overline{f(r+s)}\,dr .
```

This proves the formula on Schwartz test vectors, including normalization at zero. For a test vector $`a`$ the normalization says that $`\langle a|W(y,z)f\rangle`$ has norm $`\|a\|_2\|f\|_2`$ in $`L^2(dy\,dz/(2\pi))`$. Approximation and polarization extend the identity to all rank-one seeds and all test vectors. Summing the positive spectral decomposition gives the trace-class case.

For $`T`$ the resulting scalar factor is

```math
j(t,s)=e^{-(wt^2+s^2/w)/4}\chi(wt)\chi(s).
```

We now show that $`J_T`$ has substantial correlations with $`R`$ when $`F`$ is retained. In the squeezed coordinates the number operator is

```math
n_w=\tfrac12(X^2/w+wP^2-1).
```

The seed has $`\mathrm{Tr}(T n_w)=w\mu`$, since the two shifts in these coordinates are $`\sqrt w Z_1,\sqrt w Z_2`$. Put $`k=\lfloor D/2\rfloor\ge D/3`$. The projection onto the first $`k`$ number states of $`n_w`$ misses at most

```math
w\mu/k\le 3\delta\mu\le 1/8
```

of the trace. The sum of the largest $`k`$ eigenvalues of $`T`$ is at least the trace captured by this projection. Indeed any rank $`k`$ projection weights the eigenvalues by numbers in $`[0,1]`$ summing to $`k`$. Retain those largest eigenvalues with their eigenvectors to obtain $`T_k`$. This spectral choice ensures

```math
0\le T_k\le T,\qquad \mathrm{Tr}\,T_k\ge 7/8 .
```

At each outcome the density of $`\rho_{J_{T_k}}`$ on $`RF`$ has rank at most $`k`$. Each rank-one term of the translated seed contracts the pure state $`|\Psi\rangle`$ with a single oscillator vector, leaving one vector on $`RF`$. This is where retaining the encoder purification matters.

Let $`L(y,z)`$ project onto the support of that conditional density. This is a measurable projection field, for instance by taking the strong limit of $`H(H+aI)^{-1}`$ for the positive density $`H`$ as $`a\downarrow 0`$. Integrated against $`\rho_{J_T}`$ the test accepts with probability at least $`7/8`$, by positivity of the remainder and the total effect formula. Against $`\pi_R\otimes\mathrm{Tr}_R\rho_{J_T}`$ it accepts with probability at most $`k/D`$. In fact for every positive conditional density $`\tau`$ on $`F`$,

```math
\mathrm{Tr}[L(y,z)(\pi_R\otimes\tau)]
  \le (k/D)\,\mathrm{Tr}\,\tau .
```

At each outcome the difference of the two conditional densities is traceless. Hence the difference of acceptance probabilities is bounded by half the trace norm variation, so

```math
\tfrac12\|\Delta_{J_T}\|_{\mathrm{var}}
  \ge 7/8-k/D\ge 3/8 .
```

This estimate includes $`D=2`$.

## 4. The cost of deconvolution

The two measurements have the same Weyl operator in their characteristic functions. We construct an integrable signed kernel $`K`$ with ordinary characteristic function $`j/m`$ on the support of $`j`$, extended by zero off that support. The denominator is positive there because $`|s|\le 1/2`$ and $`\eta\ge 1/2`$.

For $`1/2\le v\le 1`$ set

```math
f_v(s)=\chi(s)/A(s/\sqrt v)
\quad (|s|\le 1/2)
```

and extend by zero. These smooth functions have uniformly bounded first two derivatives since $`A`$ is bounded away from zero on $`[-1/\sqrt 2,1/\sqrt 2]`$. Use the finite universal constant

```math
H_0=\max\left\{1,\|\chi\|_{C^2},
  \sup_{1/2\le v\le1}\|f_v\|_{C^2}\right\},
```

where the norm takes the maximum of the supremum norms through order two. With $`r=wt`$ the ratio factors as

```math
\chi(r)e^{p_1 r^2}\, f_\eta(s)e^{p_2 s^2},
```

where

```math
p_1=\frac{\eta}{4\lambda w^2}-\frac{1}{4w},
\qquad p_2=\frac{\lambda}{4\eta}-\frac{1}{4w}.
```

For a factor $`U(r)=f(r)e^{a r^2}`$ with either choice of $`f`$, define its inverse transform by

```math
k_U(x)=\frac{1}{2\pi}\int e^{-ixr}U(r)\,dr .
```

Twice integrating by parts bounds $`(1+x^2)|k_U(x)|`$ by $`(\|U\|_1+\|U''\|_1)/(2\pi)`$. On the support of length one we have $`|2r|\le 1`$. Differentiating the product thus gives

```math
\begin{aligned}
\|k_U\|_1
&\le \tfrac12 H_0 e^{|a|/4}(2+4|a|+a^2)\\
&\le H_0 e^{9|a|/4}.
\end{aligned}
```

The inverse transform of the product separates in the two coordinates. Replacing $`r`$ by $`wt`$ scales the first inverse transform to $`k_U(y/w)/w`$ with unchanged norm. Both factors are real and even. Their inverse transforms therefore give a real signed kernel with

```math
\|K\|_1\le H_0^2 e^{9(|p_1|+|p_2|)/4}.
```

Using $`D\ge 2`$, $`w=\delta D`$ and $`\lambda\le\eta`$ gives

```math
|p_1|+|p_2|\le
  \frac{N}{4c\delta^2 D^2}+\frac{1}{4\delta}+\frac14 .
```

In particular, define

```math
C_0=H_0^2 e^{9(1+1/\delta)/16},
\qquad C_1=\frac{9}{16c\delta^2}.
```

Then $`\|K\|_1\le C_0 e^{C_1N/D^2}`$ uniformly in the stated range.

## 5. Transferring the rank bound

The characteristic operator identity implies the equality of state measures

```math
\rho_{J_T}=K*\rho_M .
```

Indeed, pairing either side with any bounded operator on $`RF`$ gives finite complex measures with identical Fourier transforms. Uniqueness of scalar Fourier transforms proves equality. Partial trace commutes with this convolution, so $`\Delta_{J_T}=K*\Delta_M`$. The triangle inequality and integration give

```math
\|\Delta_{J_T}\|_{\mathrm{var}}
  \le \|K\|_1\|\Delta_M\|_{\mathrm{var}}.
```

The kernel can have negative values. Only the norm bound and the equality of measures enter this step.

Combining the rank test with decoupling now yields

```math
\frac38\le 2 C_0 e^{C_1N/D^2}\sqrt\varepsilon .
```

Squaring and rearranging proves the claimed bound with

```math
b_0=\frac{9}{256 C_0^2},\qquad b_1=2C_1 .
```

If $`D/\sqrt N`$ stays bounded below by a positive number on any subsequence, so does the error. The proof used no moments of the input state. All moment calculations concerned the auxiliary seed or the vacuum.
