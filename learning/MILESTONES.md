# Thirty milestones for the sensor and memory

[Home](../README.md) · [Gaussian optics bridge](BRIDGE.md) · [Scientific account](../science/README.md)

The first 12 milestones build a shared model for light, loss and reliable return. The next 18 follow the receiver, the obstruction for arbitrary codes and the cost of sharing the photon budget. The longer second phase connects the one-axis storage threshold to the separate precision problem with two unknown shifts and a fixed qubit. The map highlights the essential reasoning. The linked proofs supply the technical details.

Unqualified section numbers refer to [Weedbrook et al., *Gaussian Quantum Information*, v1](https://arxiv.org/abs/1110.3234v1).

## Background and preliminaries

### M01 · What sets the units?

Rescale the review’s quadratures and explain why each vacuum variance is one half. This fixes every noise factor.

Start · [Units](BRIDGE.md) · I.D, II.A

### M02 · What does a photon budget buy?

Relate the two second moments to the number operator. A bound on their sum permits long tails in photon number.

Builds on M01 · [Model](../science/model.md) · II.A

### M03 · How does a force appear?

Translate a wavefunction with momentum and convert a constant drive to net displacement through the known gain.

Builds on M01 · [Model](../science/model.md) · II.B.2

### M04 · Why squeeze one axis?

Compute the reciprocal variance of a minimum-uncertainty packet. Budgeting momentum explains the scale of position precision.

Builds on M02, M03 · [Precision](../science/precision.md) · II.B.3

### M05 · Where does the missing signal go?

Track centres and fluctuations through both beam-splitter ports. Identify the accessible attenuation and the environmental record.

Builds on M03 · [Model](../science/model.md) · II.B.6, V.B

### M06 · How accurate is a bare probe?

Add the independent vacuum variance and read the output position. Relate the result to a single measurement at fixed energy.

Builds on M04, M05 · [Precision](../science/precision.md) · II.E.1

### M07 · What does the receiver owe the sender?

Distinguish an unknown register from a classical label. A reference can reveal the loss of off-diagonal terms.

Builds on M02 · [Model](../science/model.md) · II.D

### M08 · Why keep discarded systems?

Purify the input and every channel, including encoder randomness. Locate all systems outside the receiver’s control.

Builds on M05, M07 · [Converse](../science/converse.md) · V.A

### M09 · Why does local sensitivity fall short?

Contrast the slope at a known operating point with risk across an interval. An estimator can be biased and still enter the minimax comparison.

Builds on M06 · [Precision](../science/precision.md) · II.E.1

### M10 · Which translations become phases?

Use the Fourier representation to explain how one phase ramp translates a whole wavefunction. Identify which amplitude survives a coherent change of coordinates.

Builds on M03, M07 · [Code](../science/construction.md) · II.A

### M11 · What information is in a characteristic function?

Recover the role of the vacuum factor in a Weyl expectation. This allows a comparison of noisy measurements by multiplication.

Builds on M05, M10 · [Converse](../science/converse.md) · II.A.1

### M12 · What counts as joint success?

Specify one instrument, the available systems, the energy per input and both worst-case errors. Explain why all runs belong in the comparison.

Builds on M06, M08, M09, M11 · [Model](../science/model.md) · V.B

## Narrative and innovation

### M13 · How can one packet stand in for many?

Separate each received position into a cell and a residual. The residual is sensitive to the common force.

Builds on M10, M12 · [Code](../science/construction.md)

### M14 · Where does the quantum state live?

Place logical amplitudes in disjoint angular sectors. Explain why a coherent sector extraction preserves a superposition.

Builds on M13 · [Code](../science/construction.md)

### M15 · Why does the grid have finite energy?

Use the derivative of the compact angular envelope to obtain the site second moment. Connect it to the position budget.

Builds on M02, M14 · [Code](../science/construction.md)

### M16 · What does cutting off the packet change?

Bound both the wavefunction change and the derivative cost. The latter is needed for the energy claim.

Builds on M04, M15 · [Code](../science/construction.md)

### M17 · How can all sites avoid a boundary at once?

Split the incoming vacuum by position. One tail controls the whole infinite grid, including entangled inputs.

Builds on M05, M16 · [Code](../science/construction.md)

### M18 · How does loss perturb the register?

Read the lost-port translation in momentum to obtain a random angular shift. No actual access to that port is required.

Builds on M10, M17 · [Code](../science/construction.md)

### M19 · When does recovery work?

Compare the sector margin with the phase noise and control the Gaussian tail. Trace out opposite factors to see why register recovery and the clipped estimate come from one instrument.

Builds on M06, M14, M18 · [Code](../science/construction.md) · [Test](../verification/README.md)

### M20 · How can the receiver read a second offset?

Fix one qubit and two shifts in a square of side one. Explain why the symmetric Zak phase treats both axes alike. Track the contraction of the grid sites and relate two bin parities to Bell recovery.

Builds on M10, M19 · [Two-axis bridge](BRIDGE.md#two-unknown-shifts-and-one-qubit) · [Modular proof](https://github.com/GoGoKo699/Bosonic-Displacement-Area/blob/20cfeb398df9a4bd8c5370e5198fbca2c9e929a5/science/loss.md) · Brady et al. IV.4–5, VIII.3.2

### M21 · Why average an unknown signal?

Use a smooth amplitude over allowed shifts. One uniformly good decoder must still work after averaging.

Builds on M08, M12 · [Converse](../science/converse.md)

### M22 · What would successful recovery hide?

Project onto an entangled pair and bound the residual reference correlation. Include the discarded encoder system in the test.

Builds on M07, M21 · [Converse](../science/converse.md)

### M23 · Can two conjugate variables be read together?

Locate two commuting records in different systems. Pull their Fourier characteristic back to the input and account for both noise factors.

Builds on M11, M21 · [Converse](../science/converse.md)

### M24 · How does rank detect a leak?

Truncate the comparison seed spectrally. The resulting low-rank conditional state carries too much weight to agree with a product reference.

Builds on M22, M23 · [Converse](../science/converse.md)

### M25 · What is the price of sharpening a measurement?

Divide the two characteristic multipliers only inside safe support. A signed kernel transfers the correlation at a bounded cost.

Builds on M23, M24 · [Converse](../science/converse.md)

### M26 · Which scale is unavoidable?

Combine the kernel cost and the rank test with decoupling. Compare the arbitrary-code lower bound with the grid exponent.

Builds on M19, M25 · [Converse](../science/converse.md)

### M27 · What is the sensing-only benchmark?

Choose the lost-port translation that minimizes the generator variance. Integrate over the prior to cover bias and compare with squeezed readout.

Builds on M06, M09 · [Precision](../science/precision.md)

### M28 · Where does the cost of storage enter?

Approximate the purified momentum wavefunction by interval averages. Too little position spread contradicts decoupling. Deduct the required spread from the momentum budget and explain why growing dimension makes the one-axis penalty visible.

Builds on M15, M19, M22, M23, M27 · [Precision](../science/precision.md)

### M29 · Why are two scalar precision bounds insufficient?

Move both shifts to the vacuum input and bound the sum of the two Fisher informations for a coherent state. At loss $`1/N`$, compare this bound with the two modular variances. Explain how a small bias using the known interval improves the next term.

Builds on M05, M09, M20, M27 · [Joint precision](../science/joint.md) · [Brady et al. Example II.7](BRIDGE.md#two-unknown-shifts-and-one-qubit)

### M30 · How much can the force sensor remember?

For one shift, compare a shrinking fraction of the square-root storage scale with a fixed fraction and identify why zero loss changes the answer. For two shifts and one qubit, explain why the photon budget controls the optimum below $`c=1`$ and the vacuum input sets it above.

Builds on M26, M28, M29 · [Synthesis](../science/README.md) · [Two-axis limit](../science/joint.md)
