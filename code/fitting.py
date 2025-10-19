
import numpy as np
from matplotlib import pyplot as plt
from scipy.optimize import curve_fit


def power_func(N, a, b):
    return a * N**b


def generate_C_and_N_modified(m, n):
    C = n**2 + 2*m*n
    N = 1 + m*n + m
    return C, N


m_values = np.linspace(1, 100, 100)
n_values = np.linspace(1, 100, 100)


C_values = []
N_values = []

for m, n in zip(m_values, n_values):
    C, N = generate_C_and_N_modified(m, n)
    C_values.append(C)
    N_values.append(N)


popt_power_modified, _ = curve_fit(power_func, N_values, C_values)


C_fitted_power_modified = power_func(np.array(N_values), *popt_power_modified)


plt.figure(figsize=(10, 6))
plt.scatter(N_values, C_values, label='Original C (data)', color='blue', alpha=0.6)
plt.plot(N_values, C_fitted_power_modified, label=f'Power: C = {popt_power_modified[0]:.5f}N^{popt_power_modified[1]:.5f}', color='red')
plt.xlabel('N')
plt.ylabel('C')
plt.title('Power Fitting: C = $n^2 + 2mn$ vs N')
plt.legend()
plt.grid(True)
plt.show()

