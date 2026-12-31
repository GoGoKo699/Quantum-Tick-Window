# First-tick reliability under mixed initialization

A detector should fire in a specified window, neither early nor late. The initial state
is completely mixed on a selectable subspace of rank $`r`$ in dimension $`d`$. How much
of the clockwork should be used when the total detection strength is fixed?

Let the first click terminate the experiment. Before that click the unnormalized density
matrix evolves under the static generator

```math
\mathcal L(\rho)=-i[H,\rho]+\sum_j
\left(B_j\rho B_j^\dagger-\tfrac12\{B_j^\dagger B_j,\rho\}\right)
-\tfrac12\{J,\rho\}.
```

Here $`H`$ is any Hermitian matrix, $`J\ge0`$ is the sum of monitored jump effects with
$`\mathrm{Tr}J\le\Gamma`$, and any hidden jumps obey $`\sum_j[B_j,B_j^\dagger]=0`$.
This last condition means hidden noise alone is unital. There is no external control,
additional memory or restriction on Hamiltonian bandwidth. The initial projector and all
generator parameters may be chosen together.

## Result

For $`0\lt w\le L`$, define $`c=dw/(rL)`$ and $`g=\Gamma L/d`$. The supremum probability
of a first click in $`[L-w,L]`$ obeys

```math
P^\star\le \min\{ c(1-e^{-g}),\,1-e^{-gc}\}.
```

Along every sequence with $`r\to\infty`$ and $`c,g`$ tending to finite positive
constants, the difference from this upper bound tends to zero. A single monitored port
with no hidden jumps suffices. For $`c\lt 1`$ the construction uses the full clock. Above
the transition it concentrates the detection rate onto about $`rL/w`$ active levels.
Adding levels without changing the active block is then harmless. The result concerns the
probability in one prescribed window, without conditioning on eventual detection or
normalizing by the tick rate.

## A worked example

Set the deadline to one, the initial rank to one quarter of the dimension and the rate
budget equal to the dimension. A window of width 1/8 gives c = 1/2 and a limiting success
probability near 0.3161. At width 1/2, c = 2 and the limit rises to 0.8647. In the second
case using only half the available levels doubles the decay rate per active level.
Repeated full periods become less likely.

## Proof route

- [Why two distinct probability bounds apply](survival.md)
- [Constructing the monitored port and the initial subspace](emission.md)

See [how to reproduce the example checks](../verification/README.md), the
[learning map](../learning/README.md) and [related work](../references/README.md).

[Project overview](../README.md)
