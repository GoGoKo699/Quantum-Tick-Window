# Learning map

Can a clock with an uncertain initial state place its first tick where it is needed?

The first 12 questions develop the survival probability of a detector from a single
initial vector to a rank-limited mixture. The next 18 resolve the competing bounds and
construct a clock that reaches the smaller one.

## Guided reading

M. B. Plenio and P. L. Knight,
[The quantum jump approach to dissipative dynamics in quantum optics](https://arxiv.org/pdf/quant-ph/9702007v1#page=19)
(1997), Section IV.A, especially pp. 19–24.

Section IV.A explains how an unnormalized state tracks the probability of no recorded
photon. Here its trace is the survival probability. Moving the evolution from the state
to the identity operator gives the survival effect S at each time. Subtracting the
effects at the two ends gives the first-click window effect. The extra work here is to
control its leading eigenvalues and construct a whole subspace of concentrated photon
waveforms.

[Read the model and example](../science/README.md) ·
[Find the sources](../references/README.md)

## Background

### M01 · Which tick is being timed?

Identify the first observed event and count early and absent events as failures.

Start here · [Model and result](../science/README.md)

### M02 · How does a missed click affect the state?

Use an unnormalized density operator whose trace keeps the survival probability.

Builds on M01 · [Model and result](../science/README.md)

### M03 · What does a monitored effect describe?

Relate the instantaneous detection rate to the trace pairing with a positive operator.

Builds on M02 · [Model and result](../science/README.md)

### M04 · What is the total rate budget?

Sum the monitored rate over an orthonormal basis and distinguish that trace from the
largest individual rate.

Builds on M03 · [Model and result](../science/README.md)

### M05 · Why separate hidden and monitored jumps?

Include recycling only for events that are invisible to the observer.

Builds on M02 · [Model and result](../science/README.md)

### M06 · What does unital hidden noise preserve?

Evaluate the hidden generator on the identity and relate the result to a commutator sum.

Builds on M05 · [Model and result](../science/README.md)

### M07 · How does the adjoint describe survival?

Move the dynamics onto the identity to obtain one positive effect valid for all initial
vectors.

Builds on M02, M06 · [Why two distinct probability bounds apply](../science/survival.md)

### M08 · How is the first-click window measured?

Subtract survival effects at its two endpoints to remove clicks before the window.

Builds on M07 · [Why two distinct probability bounds apply](../science/survival.md)

### M09 · How does the initial rank affect the optimum?

Average the leading eigenvalues of the window effect for a flat mixture on a chosen
subspace.

Builds on M08 · [Why two distinct probability bounds apply](../science/survival.md)

### M10 · What does the determinant retain?

Identify the product of survival eigenvalues as a constraint on simultaneous decay across
levels.

Builds on M04, M07 · [Why two distinct probability bounds apply](../science/survival.md)

### M11 · How does one port emit a waveform?

View the square of the output amplitude as the clicking density and its integral as total
detection probability.

Builds on M03 ·
[Constructing the monitored port and the initial subspace](../science/emission.md)

### M12 · Which two resources compete?

Relate the number of distinguishable initial directions to the total rate available
during the window.

Builds on M09, M10, M11 · [Model and result](../science/README.md)

## Developing the result

### M13 · Why is the no-click map subunital on both sides?

Integrate each generator applied to the identity and use positivity to bound the evolved
identity.

Builds on M06, M07 · [Why two distinct probability bounds apply](../science/survival.md)

### M14 · How do hidden jumps enter the log determinant?

Work in the survival eigenbasis and separate coherent, monitored and hidden terms.

Builds on M10, M13 · [Why two distinct probability bounds apply](../science/survival.md)

### M15 · Why does hidden noise fail to improve the determinant limit?

Compare a ratio to its logarithm and cancel the weighted log terms by unitality.

Builds on M06, M14 · [Why two distinct probability bounds apply](../science/survival.md)

### M16 · Why is the last interval disadvantaged?

Show that the aggregate click density decreases under a static positive semigroup.

Builds on M08, M13 · [Why two distinct probability bounds apply](../science/survival.md)

### M17 · What controls the trace of the window effect?

Apply arithmetic-geometric mean to total survival and allocate at most the final time
fraction.

Builds on M15, M16 · [Why two distinct probability bounds apply](../science/survival.md)

### M18 · What rank information survives before the window?

Bound the evolved projector by the identity and its trace by the initial rank even when
its rank increases.

Builds on M09, M13 · [Why two distinct probability bounds apply](../science/survival.md)

### M19 · How much can the best r directions absorb?

Apply the determinant bound to just the smallest survival eigenvalues over the window
duration.

Builds on M15, M18 · [Why two distinct probability bounds apply](../science/survival.md)

### M20 · Where do the two bounds cross?

Use concavity of the exponential loss function to identify the active branch on each side
of c = 1.

Builds on M17, M19 · [Why two distinct probability bounds apply](../science/survival.md)

### M21 · How many clock levels should be active?

Balance the space needed by the target window against the rate per active level.

Builds on M12, M20 ·
[Constructing the monitored port and the initial subspace](../science/emission.md)

### M22 · What produces the desired decaying harmonics?

Check that the triangular matrix has an equally spaced spectrum and a rank-one Hermitian
loss part.

Builds on M11, M21 ·
[Constructing the monitored port and the initial subspace](../science/emission.md)

### M23 · Why is every waveform in the span accessible?

Integrate the norm loss and use the isometry’s dimension to obtain surjectivity.

Builds on M22 ·
[Constructing the monitored port and the initial subspace](../science/emission.md)

### M24 · How much probability is lost to later periods?

Sum the repeated attenuated intensity over whole periods and extract the first-period
fraction.

Builds on M23 ·
[Constructing the monitored port and the initial subspace](../science/emission.md)

### M25 · What is the concentration matrix?

Compress the window indicator to the accessible Fourier band and compute its trace.

Builds on M21, M23 ·
[Constructing the monitored port and the initial subspace](../science/emission.md)

### M26 · Why are few eigenvalues far from zero or one?

Count Fourier pairs straddling the band boundary and bound the resulting leakage sum.

Builds on M25 ·
[Constructing the monitored port and the initial subspace](../science/emission.md)

### M27 · How many initial vectors are simultaneously useful?

Turn the leakage estimate into a dimension estimate for a uniformly concentrated
subspace.

Builds on M26 ·
[Constructing the monitored port and the initial subspace](../science/emission.md)

### M28 · Does exponential tapering spoil concentration?

Compare the largest and smallest weights in the first period at fixed scaled budget.

Builds on M24, M27 ·
[Constructing the monitored port and the initial subspace](../science/emission.md)

### M29 · How is the prescribed mixed state prepared?

Pull back the concentrated subspace and fill any remaining rank using orthogonal vectors
in the active space.

Builds on M09, M28 ·
[Constructing the monitored port and the initial subspace](../science/emission.md)

### M30 · What reliability survives an uncertain initialization?

Match both finite bounds asymptotically and distinguish the large-rank result from a
pure-state timing claim.

Builds on M20, M29 · [Model and result](../science/README.md)

[Reproduce the checks](../verification/README.md) · [Project overview](../README.md)
