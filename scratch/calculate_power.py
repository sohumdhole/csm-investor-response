import numpy as np
import scipy.stats as stats

# Inputs
sigma = 4.4214 / 100  # 4.4214%
alpha = 0.05
power = 0.80
N = 9
effect_size = 1.5 / 100  # 1.5%

# 1. Analytical approximation (t-dist)
df = N - 1
t_alpha = stats.t.ppf(1 - alpha/2, df)
t_beta = stats.t.ppf(power, df)  # this is equivalent to stats.t.ppf(1 - beta, df)
mde_approx = (t_alpha + t_beta) * (sigma / np.sqrt(N))

print(f"Analytical t-distribution MDE (N=9): {mde_approx * 100:.4f}%")

# Let's find exact required sample size for 1.5% effect using t-distribution
# We solve (t_alpha + t_beta) * sigma / sqrt(N) = effect_size
# Since t_alpha and t_beta depend on N (via df = N-1), we iterate
for n in range(2, 200):
    df_n = n - 1
    t_a = stats.t.ppf(1 - alpha/2, df_n)
    t_b = stats.t.ppf(power, df_n)
    req_mde = (t_a + t_b) * (sigma / np.sqrt(n))
    if req_mde <= effect_size:
        print(f"Required N (Analytical t-dist, effect=1.5%): {n} (gives MDE = {req_mde*100:.4f}%)")
        break

# 2. Exact Power using noncentral t-distribution
# For a given N, alpha, and true effect delta, the test statistic T = mean(CAR) / (s / sqrt(N))
# under the alternative follows a noncentral t-distribution with df = N - 1 and noncentrality parameter ncp = delta / (sigma / sqrt(N))
# Power = P(T < -t_alpha or T > t_alpha | alternative)
# Since we look for positive/negative, the power is:
# Power = 1 - T_df,ncp(t_alpha) + T_df,ncp(-t_alpha)

def exact_power(n, delta, sigma, alpha):
    df_n = n - 1
    ncp = delta / (sigma / np.sqrt(n))
    t_crit = stats.t.ppf(1 - alpha/2, df_n)
    # CDF of noncentral t
    power_val = 1 - stats.nct.cdf(t_crit, df_n, ncp) + stats.nct.cdf(-t_crit, df_n, ncp)
    return power_val

# Let's find exact N for 80% power at delta = 1.5% using noncentral t
for n in range(2, 200):
    p_val = exact_power(n, effect_size, sigma, alpha)
    if p_val >= power:
        print(f"Required N (Exact Noncentral t, power=80%, effect=1.5%): {n} (gives Power = {p_val*100:.4f}%)")
        break

# Let's check exact power for N=9 and delta = 1.5%
p_n9 = exact_power(9, effect_size, sigma, alpha)
print(f"Exact Power for N=9 at delta=1.5%: {p_n9*100:.4f}%")
