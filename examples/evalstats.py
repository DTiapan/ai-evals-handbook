"""Eval statistics with the standard library only."""
from math import sqrt, comb

Z95 = 1.96

def mean_se(scores):
    n = len(scores)
    m = sum(scores) / n
    var = sum((s - m) ** 2 for s in scores) / (n - 1)
    return m, sqrt(var / n)

def ci95(m, se):
    return m - Z95 * se, m + Z95 * se

def wilson(successes, n, z=Z95):
    p = successes / n
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return centre - half, centre + half

def paired_diff(a, b):
    d = [x - y for x, y in zip(a, b)]
    return mean_se(d)

def mcnemar_exact(b, c):
    n = b + c
    k = min(b, c)
    p = 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(p, 1.0)

def sample_size(delta, omega2, z_alpha2=1.96, z_beta=0.8416):
    return (z_alpha2 + z_beta) ** 2 * omega2 / delta ** 2

def pass_at_k(n, c, k):          # at least one of k sampled trials succeeds
    return 1 - comb(n - c, k) / comb(n, k)

def pass_hat_k(n, c, k):         # all k sampled trials succeed
    return comb(c, k) / comb(n, k)

if __name__ == "__main__":
    # 200 cases: A passes 156, B passes 140; they disagree on 44 cases.
    both, b_only_a, c_only_b, neither = 126, 30, 14, 30
    A = [1] * both + [1] * b_only_a + [0] * c_only_b + [0] * neither
    B = [1] * both + [0] * b_only_a + [1] * c_only_b + [0] * neither
    mA, seA = mean_se(A); mB, seB = mean_se(B)
    print("A", round(mA, 3), "SE", round(seA, 4), "CI", [round(x, 3) for x in ci95(mA, seA)])
    print("B", round(mB, 3), "SE", round(seB, 4), "CI", [round(x, 3) for x in ci95(mB, seB)])
    unp = sqrt(seA**2 + seB**2)
    print("unpaired diff", round(mA - mB, 3), "SE", round(unp, 4), "CI", [round(x, 3) for x in ci95(mA - mB, unp)])
    dm, dse = paired_diff(A, B)
    print("paired diff", round(dm, 3), "SE", round(dse, 4), "CI", [round(x, 3) for x in ci95(dm, dse)])
    print("McNemar exact p", round(mcnemar_exact(b_only_a, c_only_b), 4))
    print("Wilson 20/20", [round(x, 3) for x in wilson(20, 20)], " Wald would be [1,1]")
    print("Wilson 0/50", [round(x, 3) for x in wilson(0, 50)])
    print("sample size delta=.03 omega2=1/9:", round(sample_size(0.03, 1/9)))
    print("pass@1,2 n5 c2:", pass_at_k(5,2,1), pass_at_k(5,2,2), " pass^1,2:", pass_hat_k(5,2,1), pass_hat_k(5,2,2))
    print("p=.75: pass@3", round(1-(1-.75)**3,4), "pass^3", .75**3)
