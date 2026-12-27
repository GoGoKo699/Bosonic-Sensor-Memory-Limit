"""Run deterministic checks from the repository root with python3 verification/run_all.py."""

import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def transfer_errors(lam, t, s, grids):
    """Compare a raw two-port overlap with the input Weyl characteristic."""
    a, b = np.sqrt(1 - lam), np.sqrt(lam)
    q, p = 0.63, -0.47

    def joint(x, e):
        # Inverse beam splitter, displaced first excited state, vacuum.
        y, v = a * x - b * e, b * x + a * e
        return np.sqrt(2 / np.pi) * (y - q) * np.exp(
            -0.5 * ((y - q)**2 + v**2) + 1j * p * y
        )

    def bump(u):
        # Outside the support the exponential underflows to zero.
        return np.exp(-1 / np.maximum(1 - u**2, 1e-20))

    def correlation(r):
        return quad(lambda u: bump(u) * bump(u + r), max(-1, -1-r),
                    min(1, 1-r), epsabs=1e-14, epsrel=1e-13)[0]

    r2 = t*t + s*s
    weyl = (1 - r2/2) * np.exp(-r2/4 + 1j * (t*q + s*p))
    predicted = (weyl * correlation(s/a) / correlation(0)
                 * np.exp(-((a*t/b)**2 + (b*s/a)**2) / 4))

    errors = []
    for n in grids:
        u = (np.arange(n) + 0.5) * (2/n) - 1
        x, e = 10 * u[:, None], 10 * u[None, :]
        overlap = joint(x, e).conj() * joint(x + s/a, e) * np.exp(-1j*t*e/b)
        shift = np.dot(bump(u), bump(u + s/a)) / np.dot(bump(u), bump(u))
        raw = overlap.sum() * (20/n)**2 * shift
        errors.append(abs(raw - predicted))
    return errors


def transfer():
    grids = [32, 64, 128, 256]
    probes = [(0.25, 0.37, 0.52), (0.11, -0.31, 0.74),
              (0.50, 0.24, 0.39), (0.50, -0.23, -0.32)]
    errors = np.max([transfer_errors(*v, grids) for v in probes], axis=0)
    check(np.all(np.diff(errors) < 0) and errors[-1] < 2e-11,
          f"Transfer errors on successive grids {errors}")
    return {"points_per_axis": grids,
            "max_absolute_error": [float(f"{e:.3g}") for e in errors[:-1]] + ["<2e-11"]}


def sector_errors(d, m):
    """A complex pure state of a d-level register and a two-level reference."""
    k = np.arange(d)
    z = np.stack([k + 1 + 0.75j*k[::-1], (d/2)*np.exp(1.5j*k)], axis=1)
    z /= np.linalg.norm(z)
    # Midpoints avoid assigning boundary samples to one sector preferentially.
    theta = ((np.arange(m) + 0.5) / m - 0.5) * (2*np.pi)
    h = np.where(abs(theta) < np.pi/4, np.sqrt(8/m) * np.cos(2*theta), 0)
    wave = (z[:, None, :] * h[None, :, None]).reshape(d*m, 2)
    alpha = np.fft.ifft(wave, axis=0, norm="ortho")
    sites = np.fft.fftfreq(d*m) * (d*m)
    moment = np.sum(abs(alpha * sites[:, None] / d)**2)

    def rho(v):
        return np.outer(v, v.conj())

    def error(scale):
        phase = scale * np.pi / (2*d)
        shifted = alpha * np.exp(1j * phase * sites[:, None])
        y = np.fft.fft(shifted, axis=0, norm="ortho")
        # Keep the sector and reference together and trace only the offset.
        y = y.reshape(d, m, 2).transpose(0, 2, 1).reshape(2*d, m)
        target = rho(z)
        if abs(scale) == 2:
            neighbor = np.roll(z, int(np.sign(scale)), axis=0)
            target = (target + rho(neighbor)) / 2
        return np.linalg.norm(y @ y.conj().T - target)

    aligned = max(error(x) for x in [0, 1, -1, 2, -2])
    return abs(moment - 4), aligned, error(1 / np.sqrt(2))


def sectors():
    dims, grids = [2, 3, 7, 16], [64, 256, 1024]
    worst = np.max([[sector_errors(d, m) for m in grids] for d in dims], axis=0)
    moment, aligned, interior = worst.T
    check(np.all(np.diff(moment) < 0) and moment[-1] < 0.013,
          f"Scaled second moment errors {moment}")
    check(np.max(aligned) < 1e-11, f"Phase boundary errors {aligned}")
    check(interior[-1] < 1e-11 and interior[-1] < interior[0],
          f"Interior phase errors {interior}")
    return {"dimensions": dims, "points_per_sector": grids,
            "max_scaled_moment_error": np.round(moment, 6).tolist(),
            "max_aligned_error": "<1e-11", "finest_interior_error": "<1e-11"}


def finite_example():
    n, d, c, a = 3072, 3, 1, 6
    lam, eta = c/n, 1 - c/n
    b = 2*n - 4*a*a*d*d - 1
    check(b >= n and eta >= 0.5 and 3*np.sqrt(eta) > 2, "Energy or cell regime")

    # A smooth cutoff with derivative at most 8 gives ||h'||^2 <= b + 1/4
    # when the cross-multiplied excess below is at most 1/4.
    tail = np.sqrt(2) * np.exp(-b/16)
    check(16*np.sqrt(b)*tail + (64+b+0.25)*tail**2 <= 0.25, "Packet tail")
    energy = (4*a*a*d*d + 0.25 + b + 0.25 - 1) / 2

    delta = 2*tail + 2*np.sqrt(2)*np.exp(-n/(8*c))
    variance = eta/(4*b) + lam/2
    risk = variance + 4*delta
    exponent = (np.pi**2 * n) / (8*a*a*c*(2*c + 0.5)*d*d)
    memory = 2*np.exp(-exponent) + delta
    check(energy < n and 0 < risk < 1/n and 0 < memory < 1, "Finite bounds")

    def clipped_risk(u):
        def integrand(z):
            estimate = min(1, max(-1, u + np.sqrt(variance)*z))
            return (estimate-u)**2 * np.exp(-z*z/2) / np.sqrt(2*np.pi)
        return quad(integrand, -12, 12, points=[0], epsabs=1e-15)[0]

    ratios = np.array([clipped_risk(u)/variance for u in [-1, 0, 1]])
    check(np.max(abs(ratios - [0.5, 1, 0.5])) < 1e-11, f"Clipping ratios {ratios}")
    return {"N": n, "D": d, "c": c, "a": a, "b": b,
            "mean_photon_upper": energy, "mse_upper": round(risk, 12),
            "memory_half_diamond_upper": round(memory, 10),
            "comparison_clipped_mse_over_variance": np.round(ratios, 8).tolist()}


def main():
    results = {"transfer": transfer(), "sectors": sectors(), "example": finite_example()}
    output = json.dumps(results, indent=2, sort_keys=True, allow_nan=False)
    print(output)
    expected = Path(__file__).parent / "expected" / "results.json"
    check(json.loads(output) == json.loads(expected.read_text(encoding="utf-8")),
          "Rounded results differ from verification/expected/results.json")


if __name__ == "__main__":
    main()
