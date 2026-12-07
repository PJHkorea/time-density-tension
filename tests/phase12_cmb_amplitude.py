import numpy as np


def zeta_derivative_critical_line(t: float, N: int = 100) -> complex:
    """Evaluates ζ'(0.5 + i*t) via Euler-Maclaurin analytic continuation."""
    s = 0.5 + 1j * t
    n = np.arange(1, N, dtype=np.float64)
    term_sum = -np.sum(np.log(n) * (n ** (-s)))

    lnN = np.log(N)
    term_int = (N ** (1.0 - s)) * (-lnN * (s - 1.0) - 1.0) / ((s - 1.0) ** 2)
    term_half = -0.5 * lnN * (N ** (-s))
    term_b2 = (1.0 / 12.0) * (N ** (-s - 1.0)) * (1.0 - s * lnN)
    return term_sum + term_int + term_half + term_b2


def verify_cmb_vertical_amplitudes() -> None:
    """Computes normalized CMB peak amplitude ratios from Riemann Zeta anchors."""
    alpha = 1.0 / 137.035999084
    ln2 = np.log(2.0)
    pi = np.pi
    gamma = (1.0 + alpha * ln2) / (2.0 * pi)

    omega_nodes = np.array([
        14.134725141734693,
        21.022039638771555,
        25.010857580145688,
        30.424876125859513,
        32.935061587733660,
    ])

    zeta_primes = np.array([abs(zeta_derivative_critical_line(t)) for t in omega_nodes])
    well_capacity = 1.0 / (zeta_primes ** 2)

    delta_omega = np.diff(omega_nodes, prepend=omega_nodes[0] - 2.0 * pi)
    spacing_overlap = (2.0 * pi) / delta_omega

    n_space = np.arange(1, 6, dtype=float)
    tw_damping = np.exp(-((gamma * (n_space - 1)) ** 1.5))

    raw_amp = well_capacity * spacing_overlap * tw_damping
    norm_peaks = raw_amp / raw_amp[0]

    planck_obs = [1.00, 0.45, 0.44, 0.21, 0.14]
    for i in range(5):
        print(
            f"Peak l_{i+1} | |ζ'|={zeta_primes[i]:.4f} | ΔΩ={delta_omega[i]:.4f} "
            f"-> TDT Predict: {norm_peaks[i]:.3f} (Planck Obs: {planck_obs[i]:.2f})"
        )


if __name__ == "__main__":
    verify_cmb_vertical_amplitudes()
