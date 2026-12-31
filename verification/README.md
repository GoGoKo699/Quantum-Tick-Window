# Reproducing the checks

Compare first-click probabilities from a matrix exponential and from integrals of the
emitted waves.

## Run locally

From the project root in a Python 3.12 environment, install the
[tested dependencies](requirements.txt) and run [the program](check.py). The calculations
need no data files.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

## Comparison

The same window is evaluated two ways. Matrix exponentials of the triangular clock
generator give its effect directly. Integrals of the exponentially tapered harmonics give
a generalized eigenvalue problem in a different basis. Their spectra must agree. The
example uses initial rank one quarter of the dimension and normalized budget g = 1.

## What to expect

The largest spectral discrepancy stays below 10⁻¹⁰. At dimension 80 the probabilities are
about 0.306998 and 0.831455 at widths 0.125 and 0.5. At dimension 160 they are about
0.310973 and 0.846037. The examples test the finite construction against the upper
bounds, without assuming exact saturation at finite rank.

The [proof](../science/README.md) gives the full validity conditions.

[Project overview](../README.md) · [Learning map](../learning/README.md)
