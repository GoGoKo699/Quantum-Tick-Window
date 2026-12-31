# Why two distinct probability bounds apply

[Model and result](README.md) · [Learning map](../learning/README.md)

Write $`\Phi_t=e^{t\mathcal L}`$, $`S_t=\Phi_t^*(I)`$. Both $`\Phi_t`$ and its adjoint
are subunital because their generators take the identity to $`-J`$ and they preserve
positivity. In particular they also do not increase traces of positive operators. The
survival effect $`S_t`$ is positive definite at finite time, since the trajectory without
even a hidden jump has an invertible propagator.

The key inequality is $`\ln\det S_t\ge-\Gamma t`$. In an eigenbasis of $`S_t`$ with
eigenvalues $`s_a>0`$, differentiate the left side using $`\dot S=\mathcal L^*(S)`$. The
Hamiltonian term vanishes and the detection term is $`-\mathrm{Tr}J`$. The hidden
contribution is

```math
\sum_{j,a,b}|(B_j)_{ab}|^2(s_a/s_b-1)
\ge \sum_{j,a,b}|(B_j)_{ab}|^2(\ln s_a-\ln s_b)=0,
```

since aggregate squared row and column sums agree. Integrate from $`S_0=I`$.

The window effect is $`M=S_{L-w}-S_L=\Phi_{L-w}^*(I-S_w)`$. The trace click density
$`-\mathrm{Tr}\dot S_t=\mathrm{Tr}\Phi_t^*(J)`$ decreases with time, by the
semigroup law and trace contraction. Consequently the last fraction $`w/L`$ of the
interval receives at most that fraction of the integrated trace. Arithmetic-geometric
mean and the determinant bound give

```math
rP\le\mathrm{Tr}M\le\frac wL\mathrm{Tr}(I-S_L)
\le \frac{dw}{L}(1-e^{-g}).
```

For the other branch, the evolved initial projector $`\Phi_{L-w}(\Pi)`$ is bounded by the
identity and has trace at most $`r`$. Pairing it with $`I-S_w`$ is bounded by the sum of
the top $`r`$ eigenvalues of that effect. The smallest $`r`$ eigenvalues of $`S_w`$ have
product at least $`e^{-\Gamma w}`$ since the rest are at most one. Their sum is therefore
at least $`r e^{-\Gamma w/r}`$, giving the second bound.

---

Previous · [Model and result](README.md)

Next · [Constructing the monitored port and the initial subspace](emission.md)
