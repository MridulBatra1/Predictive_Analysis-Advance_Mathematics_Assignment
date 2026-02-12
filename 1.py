import pandas as pd
import numpy as np
from scipy.optimize import minimize

data = pd.read_csv("C:/Users/hp/Downloads/data.csv/data.csv", encoding="latin1")
r = 102317082

no2_vals = data["no2"].dropna()
x_vals = no2_vals.to_numpy(dtype=float)

a_val = 0.05 * (r % 7)
b_val = 0.3 * ((r % 5) + 1)

z_vals = x_vals + a_val * np.sin(b_val * x_vals)

def nll(theta, sample):
    lam = theta[0]
    mu = theta[1]
    c = theta[2]

    if lam <= 0 or c <= 0:
        return 1e10

    exponent = -lam * (sample - mu) ** 2
    density = c * np.exp(exponent)
    density[density < 1e-12] = 1e-12

    return -np.sum(np.log(density))

start = [
    1.0 / (2 * np.var(z_vals)),
    np.mean(z_vals),
    1.0
]

opt = minimize(nll, start, args=(z_vals,), method="L-BFGS-B")
lam_est, mu_est, c_est = opt.x

print("Lambda =", lam_est)
print("Mu =", mu_est)
print("C =", c_est)
