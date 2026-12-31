# A quantum clock with a target window

**Can a clock with an uncertain initial state place its first tick where it is needed?**

A static clock has $`d`$ levels, an initial state uniform on $`r`$ of them and a total
monitored rate budget $`\Gamma`$. A trial succeeds only when the first click occurs in
the final interval of width $`w`$ before a deadline $`L`$. **Above a critical window
width, a single detector can reach the limit while leaving some levels idle.**

```math
P^\star\le\min\{c(1-e^{-g}),\,1-e^{-gc}\}.
```

Here $`c=dw/(rL)`$ and $`g=\Gamma L/d`$. The bound becomes exact in the limit as $`r`$
grows and both ratios approach positive finite constants. One monitored port suffices.

The generator is time independent. The rate budget bounds the trace of the monitoring
effect. Hidden noise must be unital. There is no separate Hamiltonian bandwidth cap or
mid-run feedback.

## Where does the change of regime come from?

The spectrum of the no-click evolution limits the total detection probability. The
initial rank also limits how much probability can fit in a short window. A static emitter
realizes a space of Fourier modes with a common decay envelope. Choosing concentrated
combinations places the initial mixture inside that window as efficiently as the two
constraints permit.

## Read the argument

- [Model, main result and example](science/README.md)
- [Why two distinct probability bounds apply](science/survival.md)
- [Constructing the monitored port and the initial subspace](science/emission.md)
- [Learning map and guided reading](learning/README.md)
- [Related results and bibliography](references/README.md)
- [Question index](llms.txt)

## Reproduce the checks

Compare first-click probabilities from a matrix exponential and from integrals of the
emitted waves. Run these commands from the project root with Python 3.12.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

See the [verification guide](verification/README.md) for the comparison and its limits.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
