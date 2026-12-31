"""Compare semigroup effects against an independent Fourier integration."""
import numpy as np
from scipy.linalg import expm, eigvalsh


def test_window(d, r, w):
    # L = 1 and g = 1, so the trace budget is d.
    active = min(d, int(np.ceil(r / w)))
    rate = d / active
    omega = 2 * np.pi * (np.arange(active) - (active - 1) / 2)
    a = -1j * np.diag(omega)
    a -= rate * (np.tril(np.ones((active, active))) - 0.5 * np.eye(active))
    j = np.ones((active, active)) * rate
    assert np.linalg.norm(a + a.conj().T + j) < 1e-10

    before = expm(a * (1 - w))
    after = expm(a)
    effect = before.conj().T @ before - after.conj().T @ after
    values = eigvalsh(effect)

    # Integrate pairs of damped harmonics over the target and full half-line.
    z = rate + 1j * (omega[None, :] - omega[:, None])
    integral = (np.exp(-z * (1 - w)) - np.exp(-z)) / z
    complete = 1 / z
    reference = eigvalsh(integral, complete)
    discrepancy = max(abs(values - reference))
    assert discrepancy < 1e-10

    probability = values[-r:].mean()
    c = d * w / r
    bound = min(c * (1 - np.exp(-1)), 1 - np.exp(-c))
    print(f"d = {d}, r = {r}, w = {w}, D = {active}")
    print(f"  P {probability:.8f}, ceiling {bound:.8f}, error {discrepancy:.3g}")
    assert 0 <= probability <= bound + 1e-11
    return probability


if __name__ == "__main__":
    for d in [80, 160]:
        test_window(d, d // 4, 0.125)
        test_window(d, d // 4, 0.5)
