"""Finite checks of the joint information bound and endpoint correction."""
import math
from scipy.integrate import quad
from scipy.optimize import minimize_scalar

pi = math.pi


def compare(N, c):
    loss = c/N
    s = math.sqrt(1-loss)
    m = min(N, (1-loss)/loss)
    w = ((1+loss*m)/(math.sqrt(m+1)+s*math.sqrt(m)))**2

    # Optimize over the fraction delivered through the signal port.
    def trace_bound(fraction):
        A, B = fraction/s, (1-fraction)/math.sqrt(loss)
        return 2*(A*math.sqrt(N)+math.hypot(A*math.sqrt(N+1), B))**2

    opt = minimize_scalar(trace_bound, method="bounded", bounds=(0, 1))
    if not opt.success:
        raise AssertionError(opt.message)
    best = min(trace_bound(0), trace_bound(1), opt.fun)
    if not math.isclose(best*w, 2, rel_tol=2e-9):
        raise AssertionError((N, c, best*w))

    # Compare with the two separately optimized scalar bounds.
    scalar = loss/2+s*s/(4*(N+.5))
    if c == 1 and not (N*2*scalar < 1.51 and abs(N*2*w-2) < 1e-10):
        raise AssertionError("Scalar and joint scales were confused")
    return best*w


def endpoint(w, t):
    h = w**.25
    D, b = 1+2*h, (1+h)/2
    scale = math.sqrt(w)

    # Compute the change from the uncorrected risk directly in normal units.
    def change(z):
        x = min(b, max(-b, t+scale*z))
        f = -2*pi/D*math.tan(pi*x/D)
        return (2*z*f/scale+f*f)*math.exp(-z*z/2)/math.sqrt(2*pi)

    gain = quad(change, -12, 12, epsabs=1e-9, epsrel=1e-11)[0]
    if abs(gain+4*pi*pi/D**2) > 1e-7:
        raise AssertionError((t, w, gain))
    return gain


if __name__ == "__main__":
    for n in (128, 4096):
        for c in (.25, .75, 1., 1.25, 3.):
            print(f"N={n}, c={c:g}, trace bound times w = {compare(n, c):.10f}")
    for shift in (0., .45, .5):
        print(f"shift={shift:g}, scaled risk change = {endpoint(1e-6, shift):.8f}")
