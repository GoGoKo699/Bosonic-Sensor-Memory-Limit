# Why the square root appears

[Home](../README.md) · [Theorem](model.md#theorem) · [Related work](../references/RELATED_WORK.md)

The force translates every packet by the same amount. That common motion carries the signal. Loss couples the packet locations to the environment. The resulting random phase on the site amplitudes has width of order $`1/\sqrt N`$. A code with $`D`$ angular sectors can tolerate phases of order $`1/D`$. Comparing the two scales predicts the threshold for the grid. Establishing it for arbitrary codes requires another argument.

| Question | Argument |
| --- | --- |
| [What does a successful run return?](model.md) | Fix the unknown shift, the energy constraint, the reference and the two error criteria. |
| [Can the receiver avoid reading the stored data?](construction.md) | Read only the packet offset. Preserve coherence across cells and correct a common angular shift. Bound Gaussian tails uniformly over all grid sites. |
| [Could a different code evade the grid scale?](converse.md) | Average over allowed shifts. A measurement of the lost port and the shift environment, combined with a rank test, forces a minimum error for every encoder. |
| [What changes below the threshold?](precision.md) | Reliable storage takes position spread away from the momentum budget. Bound that cost with the momentum marginal of the same measurement. |

## Joint readout on a square

The [two-axis theorem](joint.md) keeps one qubit and replaces the scalar shift by two independent unknown components in a closed square of side one. At loss $`1/N`$ the vacuum port alone can generate the whole parameter family in a comparison experiment. The two probability derivatives then share one complex amplitude. This gives a stronger lower bound than treating each axis separately. The companion construction matches the bound through second order using the known square.

## A useful distinction

An error rate that tends slowly to zero still counts as reliable. Take $`D=\lfloor\sqrt N/\log\log N\rfloor`$ for large enough $`N`$. The register loses only about $`\log_2\log\log N`$ qubits relative to half the base-two logarithm of the photon budget. Its error still vanishes. A fixed deficit in qubits would leave the dimension at a constant fraction of the boundary and would fail.

The [finite example](../verification/README.md#a-finite-example) checks a three-level register. The limiting statement also covers arbitrarily large dimensions subject to the same scale separation.
