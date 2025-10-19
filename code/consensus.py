import numpy as np
import matplotlib.pyplot as plt
from scipy.special import comb

m = 31
n = 31
Pf_values = np.arange(0, 0.41, 0.01)
num_trials = 100
P_P_sim = np.zeros(len(Pf_values))


def Pg_func(Pf, n):
    Pg = 0
    lower_bound = int(np.floor(n / 3)) + 1
    for g in range(lower_bound, n + 1):
        Pg += comb(n, g) * (Pf ** g) * ((1 - Pf) ** (n - g))
    return Pg


for k, Pf in enumerate(Pf_values):
    success_count = 0

    for trial in range(num_trials):

        node_states_layer1 = np.random.rand(m) < Pf
        faulty_nodes_layer1 = np.sum(node_states_layer1)


        if faulty_nodes_layer1 <= np.floor(m / 3):
            group_failures = 0


            for i in range(m):
                group_states = np.random.rand(n) < Pf
                faulty_nodes_group = np.sum(group_states)


                if faulty_nodes_group > np.floor(n / 3):
                    group_failures += 1


            if group_failures <= np.floor(m / 2):
                success_count += 1


    P_P_sim[k] = success_count / num_trials

# 绘制成功率曲线
plt.figure(figsize=(10, 6))
plt.plot(Pf_values, P_P_sim, 'b-', linewidth=2)
plt.xlabel('Failure Probability (P_f)')
plt.ylabel('Success Probability (P_P)')
plt.title('PBFT Success Probability vs Failure Probability')
plt.grid(True)
plt.xlim(0, 0.4)
plt.ylim(0, 1)
plt.show()