# Force sensing while storing a quantum register

[Construction](../science/construction.md) · [Memory bound](../science/converse.md) · [Precision](../science/precision.md) · [BibTeX](references.bib)

## The closest construction

[Bai et al., Fig. 1 and Eqs. (1)–(5)](https://arxiv.org/pdf/2610.39208#page=2) encode a qubit in the amplitudes of separated packets. The force moves a coordinate common to the packets. They derive the same attenuation followed by displacement, read a Ramsey probe and cancel successive orders of loss using binomial weights. Their probe statistics are exactly independent of the logical input.

Here the receiver measures a continuous position offset and recovers a growing register from the coherent cell labels. We allow any final instrument. A comparison restricted to the same binary probe would require a separate analysis.

## What one use costs

The encoder puts a $`D`$-level register in one oscillator with mean photon number at most $`N`$ for every input. The oscillator undergoes vacuum loss of fraction $`c/N`$ for fixed $`c>0`$, followed by an unknown position shift in $`[-1,1]`$. No other system carries the input to the receiver.

* **Storage.** The infimum of the worst-case logical half-diamond error vanishes exactly when $`D=o(\sqrt N)`$. For $`D\ge 2`$ in this regime it is $`\exp[-\Theta_c(N/D^2)]`$. The lower bound holds for arbitrary encoders even without an energy budget or a sensing requirement.
* **Sensing.** The minimax mean-square error without storage is $`R_0(N)=(1/8+c/2)/N+O_c(N^{-2})`$. For $`D\to\infty`$ with $`D=o(\sqrt N)`$, the smallest achievable excess over $`R_0(N)`$ with vanishing memory error is $`\Theta_c(D^2/N^2)`$. One instrument attains this order and the exponential memory bound while preserving the leading sensing constant.

## Ingredients and scope

[Latune et al., Eqs. (9)–(12)](https://arxiv.org/pdf/1210.3316#page=3) optimize a displacement of the environment to bound Fisher information and identify the squeezed probe and quadrature readout. [Zhuang, Zhang and Shapiro, Eq. (3)](https://arxiv.org/pdf/1711.10459#page=2) give the corresponding homodyne variance after squaring their one-sensor error and converting quadrature units. The [van Trees inequality](https://doi.org/10.1002/0471221082), also treated by [Gill and Levit](https://doi.org/10.2307/3318681), gives a global bound even for biased estimates. The additional cost follows because recovery requires a position second moment of order at least $`D^2`$, leaving less energy for momentum spread.

[Gottesman, Kitaev and Preskill](https://arxiv.org/abs/quant-ph/0008040) introduced oscillator grids for correcting shifts. [Shaw, Doherty and Grimsmo](https://arxiv.org/abs/2210.14919) describe decoding by discarding a stabilizer subsystem. For photon loss, [Albert et al.](https://arxiv.org/abs/1708.05010) compare single-mode codes, [Hastrup and Andersen](https://arxiv.org/abs/2112.01425) study teleportation recovery, [Harris et al.](https://arxiv.org/abs/2504.13497) derive logical channels and [Zheng et al.](https://arxiv.org/abs/2412.06715) relate recovery to lattice geometry and energy. [Labarca et al.](https://arxiv.org/abs/2506.20627) use stabilized grids to sense both quadratures continuously.

The [MacWilliams bounds of Burchards, §§5–6](https://arxiv.org/pdf/2502.09514#page=13) concern displacement detection distance, conditioning on no detected error. [Xiao](https://arxiv.org/abs/2607.14920) develops a three-point identity. Here recovery counts every run. Following the information–disturbance principle of [Kretschmann, Schlingemann and Werner](https://arxiv.org/abs/quant-ph/0605009) and the complementary-channel perspective of [Bény and Oreshkov](https://arxiv.org/abs/0907.5391), the converse tests what the environment can learn. A signed convolution relates a low-rank approximation of a phase-space measurement to the measurement available to the environment.

## Nearby problems

[Wilde](https://arxiv.org/abs/2609.16608) studies many uses above pure-loss capacity. [Bosonic Noise Dimension](https://github.com/GoGoKo699/Bosonic-Noise-Dimension/tree/b25feb88bdccf988b1980cf5754ef12ce53de29a) gives capacity $`\tfrac12\log_2 N+O(1)`$ for independent uniform shifts on a fixed interval along one axis. That rate alone cannot distinguish $`D\asymp\sqrt N`$ from $`D=\sqrt N/\log N`$. [Bosonic Phase Memory](https://github.com/GoGoKo699/Bosonic-Phase-Memory/tree/b64226940050fef6d6605de8e2e424298ffd3ee9) uses Fourier cells for random rotations. Here loss induces a phase error on the packet labels. [Munar-Vallespir and Nötzel](https://arxiv.org/abs/2411.11604) pair classical messages with reflectivity estimation from returned light.

## Two unknown displacement components

The [two-axis proof](../science/joint.md) starts from the coherent-state implementation of an attenuated displacement in [Sharma and Wilde, Eqs. (18)–(19)](https://arxiv.org/pdf/1810.12335). The general strategy of encoding a channel parameter in an environment state appears in [Takeoka and Wilde](https://arxiv.org/abs/1611.09165). The real and imaginary directions of a single pure-state tangent give a special case of the information tradeoff in [Gill and Massar](https://arxiv.org/abs/quant-ph/9902063). We derive the needed bound directly and split the displacement between both inputs to include the signal energy.

The earlier [lossless Zak readout](https://github.com/GoGoKo699/Bosonic-Displacement-Area/blob/329116cf2ceadaad02d6c526487eaf5a59c36d25/science/readout.md) separates logical information from two offsets. Its [lossy extension](https://github.com/GoGoKo699/Bosonic-Displacement-Area/blob/20cfeb398df9a4bd8c5370e5198fbca2c9e929a5/science/loss.md) supplies the one-mode implementation and parity tests. Together these arguments identify the worst-case precision with the recovered qubit and explain the transition at $`c=1`$. The bounded normal mean improvement follows the classical work of [Bickel](https://doi.org/10.1214/aos/1176345646) and [Levit](https://doi.org/10.1137/1125066). The Gaussian approximation transfers it to the same quantum readout uniformly up to the corners.
