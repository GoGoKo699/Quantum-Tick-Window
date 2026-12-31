# Constructing the monitored port and the initial subspace

[Model and result](README.md) · [Learning map](../learning/README.md)

Choose $`D=\min(d,\lceil rL/w\rceil)`$ active levels. Set $`\gamma=\Gamma/D`$ and
$`\omega_j=2\pi(j-(D-1)/2)/L`$ for $`0\le j\lt D`$. Take a lower triangular no-click
matrix $`A`$ with diagonal $`-\gamma/2-i\omega_j`$ and every entry strictly below the
diagonal equal to $`-\gamma`$. If $`v`$ has each entry $`\sqrt\gamma`$, then
$`A+A^\dagger=-vv^\dagger`$. This is an allowed single-port generator with
$`J=vv^\dagger`$, $`H=i(A-A^\dagger)/2`$, and no hidden jumps. Unused levels are
disconnected and initially empty. The Hamiltonian norm is at most $`\pi D/L+\Gamma/2`$ by
the row bound.

Every initial vector $`a`$ emits amplitude $`f_a(t)=v^\dagger e^{At}a`$. Its integrated
squared magnitude on the positive half-line is $`\|a\|^2`$ by differentiating the
surviving norm and using strict decay. The distinct eigenvalues of $`A`$ imply that these
amplitudes lie in the space of $`D`$ harmonics times $`e^{-\gamma t/2}`$, with a common
phase factor. Since the map is isometric and the space has dimension $`D`$, it is onto.
The squared modulus repeats every period with attenuation $`e^{-\gamma L}`$.

[Quantum Single Sink Reset](https://github.com/GoGoKo699/Quantum-Single-Sink-Reset/blob/623677b5a4f143730bb3ebcb2de024bc4ad25765/science/static-design.md)
gives the same common-decay spectrum in a real nearest-neighbor chain. Equal survival
after a period alone does not identify which initial vectors concentrate their radiation
at the end of that period.

## How many vectors can concentrate in the window?

Rescale a period to $`[0,1]`$, set $`a=w/L`$ temporarily and $`m=Da`$. For the untapered
harmonics use the concentration matrix $`C`$ obtained by compressing multiplication by
the indicator of $`[1-a,1]`$ to the first $`D`$ Fourier modes. Its eigenvalues lie in
$`[0,1]`$, its trace is $`m`$, and

```math
\begin{aligned}\mathrm{Tr}(C-C^2)&
=\sum_{h\ne0}\min(D,|h|)\,|\widehat{\mathbf 1}_{[1-a,1]}(h)|^2
\\&=O(1+\ln(1+m)).\end{aligned}
```

The equality counts pairs with one Fourier index outside the band, by Parseval. For the
bound use $`|\widehat{\mathbf 1}(h)|\le\min(a,1/(\pi|h|))`$ and split the sum at $`1/a`$
and $`D`$. Hence the trace in eigenvalues below $`1-m^{-1/3}`$ is at most
$`O(m^{1/3}\ln(1+m))`$. A subspace of dimension at least $`m-o(m)`$ has window fraction
$`1-o(1)`$ uniformly over its vectors.

Here $`m/r\to\min(c,1)`$ and $`\gamma L\to g\max(1,c)`$ with the limiting parameters
understood. The exponential weight within the first period therefore changes the relative
leakage by a bounded factor. On the whole half-line the window probability for each
normalized vector in the associated emission subspace is at least
$`(1-e^{-\gamma L})(1-o(1))`$. Pull this subspace back by the isometry. Take up to $`r`$
orthonormal vectors in it and complete to rank $`r`$ within the active space. Their
uniform mixture reaches $`\min(c,1)(1-e^{-g\max(1,c)})`$ in the limit, equal to the
smaller bound by concavity. This proves sharpness.

---

Previous · [Why two distinct probability bounds apply](survival.md)

Next · [Earlier work and sources](../references/README.md)
