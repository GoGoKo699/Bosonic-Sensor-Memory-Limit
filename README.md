# How much can a force sensor remember?

**One oscillator can sense a displacement at the leading precision of a dedicated probe while protecting a growing quantum register.** With at most $`N`$ photons on average and vacuum loss fraction $`c/N`$ for fixed $`c>0`$, the number of reliably stored levels must grow more slowly than $`\sqrt N`$. Every dimension sequence below that boundary works.

The force produces an unknown position shift in $`[-1,1]`$ after attenuation. A single receiver must return an arbitrary input state and estimate the shift. There is no spare memory during exposure. Even a receiver that gives up on estimating the shift faces the same storage limit.

## What does storage cost?

Let $`D\ge2`$ count **levels**. A register of ten qubits has 1,024 levels. In the regime $`D=o(\sqrt N)`$, one encoder and one readout achieve all three bounds.

| Quantity | Optimal behavior |
| --- | --- |
| [Worst logical error](science/converse.md) | Half-diamond error $`\exp[-\Theta_c(N/D^2)]`$ |
| [Worst displacement error](science/precision.md) | Mean square $`(1/8+c/2+o(1))/N`$ |
| [Extra mean-square error due to storage](science/precision.md#the-second-order-price) | Order $`D^2/N^2`$ above the sensing-only optimum when $`D\to\infty`$ |

For example, $`D=\lfloor N^{1/3}\rfloor`$ makes the memory error exponentially small in $`N^{1/3}`$. The extra sensing cost falls as $`N^{-4/3}`$. At a fixed positive fraction of $`\sqrt N`$ the memory error stays bounded away from zero.

## How the readout works

A grid of narrow packets moves with the force. The receiver reads the offset **within** a cell while keeping the cell number coherent. A Fourier transform of that number separates the logical amplitudes into angular sectors. The receiver returns the sectors as a quantum register. Measuring which sector occurred would destroy superpositions.

The [construction](science/construction.md) allows ideal control, continuous measurements and an infinite grid of finite mean energy. The [model and theorem](science/model.md) specify which resources count. The exact constants in the memory exponent and the extra sensing cost remain open.

## What changes with two unknown shifts?

Fix one qubit and let position and momentum each shift by up to one half after loss. At loss fraction $`1/N`$ the sharp summed mean-square error is $`2/N-8\pi^2/N^2+o(N^{-2})`$. A [joint information bound](science/joint.md) accounts for the fact that one measurement must resolve both shifts.

[Bosonic Displacement Area](https://github.com/GoGoKo699/Bosonic-Displacement-Area) supplies the [modular readout](https://github.com/GoGoKo699/Bosonic-Displacement-Area/blob/20cfeb398df9a4bd8c5370e5198fbca2c9e929a5/science/loss.md) that reaches the leading term with exponentially small logical error. Adjusting the reported estimates for the known endpoints reaches the next term. The growing-register result above concerns a single unknown shift.

## Reading and reproduction

- [Scientific account](science/README.md) · [Prior work](references/RELATED_WORK.md) · [Bibliography](references/references.bib)
- [From Gaussian optics to the code](learning/BRIDGE.md) · [30 milestones](learning/MILESTONES.md) · [Reading guide](llms.txt)
- [Numerical checks and finite example](verification/README.md) require Python 3, NumPy and SciPy. Run from the repository root.

```sh
python3 verification/run_all.py
python3 verification/check_joint.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
