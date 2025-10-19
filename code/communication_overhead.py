
import numpy as np
import matplotlib.pyplot as plt

def pbft_communication(N):
    return N**2

def double_layer_pbft_communication(N):
    return 1.9 * N**(4/3)

def lc_pbft_communication_new(N):
    return 2.76103 * N**1.00798

def sg_pbft_communication(n):
    return ((n + 3) * n) / 2

N_values_adjusted = np.linspace(0, 200, 100)
n_values_adjusted = np.linspace(0, 200, 100)

pbft_values_adjusted = pbft_communication(N_values_adjusted)
double_layer_values_adjusted = double_layer_pbft_communication(N_values_adjusted)
lc_pbft_values_adjusted = lc_pbft_communication_new(N_values_adjusted)
sg_pbft_values_adjusted = sg_pbft_communication(n_values_adjusted)

plt.figure(figsize=(10, 6))
plt.plot(N_values_adjusted, pbft_values_adjusted, label='$C = N^2$ (PBFT)', color='blue')
plt.plot(N_values_adjusted, double_layer_values_adjusted, label='$C = 1.9N^{4/3}$ (Double-Layer PBFT)', color='green')
plt.plot(N_values_adjusted, lc_pbft_values_adjusted, label='$C = 2.76103N^{1.00798}$ (LC-PBFT)', color='red')
plt.plot(n_values_adjusted, sg_pbft_values_adjusted, label='$C = \\frac{(n+3)n}{2}$ (SG-PBFT)', color='orange')

plt.xlabel('N (Number of Nodes)')
plt.ylabel('Communication Overhead')
plt.title('Communication Overhead of Different PBFT Variants')

plt.legend(loc='upper center', bbox_to_anchor=(0.55, 1))

plt.grid(True)


plt.xlim(0, 200)
plt.ylim(0, 2500)

plt.show()