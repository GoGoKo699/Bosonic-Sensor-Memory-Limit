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

## Reading and reproduction

- [Scientific account](science/README.md) · [Prior work](references/RELATED_WORK.md) · [Bibliography](references/references.bib)
- [From Gaussian optics to the code](learning/BRIDGE.md) · [30 milestones](learning/MILESTONES.md) · [Reading guide](llms.txt)
- [Numerical checks and finite example](verification/README.md) require Python 3, NumPy and SciPy. Run from the repository root.

```sh
python3 verification/run_all.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
