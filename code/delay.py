
import numpy as np
import matplotlib.pyplot as plt


regions = ['Shanghai to Shanghai', 'Shanghai to Tokyo', 'Shanghai to Los Angeles', 'Shanghai to Sydney', 'Shanghai to Paris']
random_delay = [30, 90, 200, 250, 300]
geo_delay = [20, 70, 150, 210, 260]

random_cost = [1.0, 1.5, 2.5, 3.0, 3.5]
geo_cost = [1.0, 1.2, 2.0, 2.5, 3.0]

bar_width = 0.35

fig, ax1 = plt.subplots(figsize=(12, 6))


index = np.arange(len(regions))
bars1 = ax1.bar(index, random_delay, bar_width, label='Random Grouping', color='#6495ED')
bars2 = ax1.bar(index + bar_width, geo_delay, bar_width, label='Geographical Grouping', color='cyan')

ax1.set_xlabel('Region')
ax1.set_ylabel('Communication Delay (ms)', color='blue')
ax1.set_title('Comparison of Communication Delay and Cost: Random vs Geographical Grouping')
ax1.set_xticks(index + bar_width / 2)
ax1.set_xticklabels(regions, rotation=0)  # Horizontal labels

# Line chart for communication cost
ax2 = ax1.twinx()
ax2.plot(index, random_cost, color='#FFA500', marker='o', linestyle='--', label='Random Grouping Cost')
ax2.plot(index, geo_cost, color='#DC143C', marker='o', linestyle='--', label='Geographical Grouping Cost')

ax2.set_ylabel('Communication Cost (arbitrary units)', color='#FFA500')
ax2.tick_params(axis='y', labelcolor='#FFA500')

# Legends
ax1.legend(loc='upper left')
ax2.legend(loc='upper right')

plt.tight_layout()
plt.show()