# From Gaussian optics to a quantum memory

[Home](../README.md) · [Milestones](MILESTONES.md) · [Scientific account](../science/README.md)

Use Christian Weedbrook, Stefano Pirandola, Raúl García-Patrón, Nicolas J. Cerf, Timothy C. Ralph, Jeffrey H. Shapiro and Seth Lloyd, [*Gaussian Quantum Information*, arXiv:1110.3234v1](https://arxiv.org/abs/1110.3234v1). The links below use the pagination of that version. The review supplies the oscillator tools. The code, the receiver and the storage lower bound require further steps.

## Start with one narrow packet

Read [II.A and II.B.1–3](https://arxiv.org/pdf/1110.3234v1#page=4) for the quadratures, vacuum, displacements and squeezing. The review uses vacuum variance one. Divide its two quadratures by $`\sqrt2`$ to get our $`X,P`$. Thus $`[X,P]=i`$ and the vacuum has variance $`1/2`$ on each axis. Squared displacement errors also divide by two.

A squeezed vacuum with momentum variance $`b`$ has position variance $`1/(4b)`$. Narrowing position raises the energy because $`2n+1=X^2+P^2`$. With mean photon number $`N`$, the narrowest pure squeezed vacuum has $`b`$ close to $`2N`$. This is where the factor $`1/8`$ in the leading risk enters.

## Follow both output ports

Read [II.B.6](https://arxiv.org/pdf/1110.3234v1#page=8) for the beam splitter and [V.B](https://arxiv.org/pdf/1110.3234v1#page=20) for a one-mode pure-loss channel. Match the signal output by its input coefficient $`\sqrt\eta`$, since signs and port order can vary. The other input is vacuum.

In our [model](../science/model.md), an input centre at $`x`$ moves to $`\sqrt\eta x+u`$ at the receiver and $`-\sqrt\lambda x`$ at the lost port. The receiving variance becomes

```math
\frac{\eta}{4b}+\frac{\lambda}{2}.
```

[Section II.E.1](https://arxiv.org/pdf/1110.3234v1#page=12) describes quadrature readout. A position measurement now gives a displacement estimate on a single packet. Applied directly to a superposition of distant packets it would also expose the packet label. That extra information could destroy the stored state.

## Change what is measured

Imagine two packets centred six units apart. The same shift of 0.2 moves both. An apparatus that records the full position reveals which packet moved. The [receiver](../science/construction.md) first splits position into a cell number and an offset. It measures only the offset. Even if a later program erased the cell number from a full measurement record, that would leave the original loss of coherence in place.

An unknown phase on the cells acts as a shift after a Fourier transform. The code separates amplitudes into angular sectors with unused margins. The decoder transfers each sector index coherently to the output register and discards the common offset. These operations go beyond the Gaussian model in the review.

## Reverse the argument

The [memory proof](../science/converse.md) asks what an inaccessible observer could learn. Average the unknown displacement, retain its coherent record and measure the record in a Fourier basis. This gives a noisy momentum observation. The lost port separately gives a noisy position observation. These measurements act on different systems, so their compatibility respects the uncertainty relation.

The signed convolution in the proof is a comparison of correlations. Its kernel need not describe a physical detector. The [precision proof](../science/precision.md) uses only the momentum observation. If the input spread too little in position, its momentum wavefunction would vary slowly. A few vector averages could then capture too much of the reference state. That contradicts the independence required by reliable recovery.

See the [milestones](MILESTONES.md) for the full sequence from quadrature units to the extra sensing cost.
