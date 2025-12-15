import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv('/workspace/dataset3.csv')

# Split groups
caffeine = df[df['Drug'] == 'caffeine']
vehicle = df[df['Drug'] == 'vehicle']

variables = ['Cell_Count', 'Thin_Spine', 'Mushroom_Spines', 'Stubby_Spines']

results = {}

print("--- Analysis Results ---")

for var in variables:
    group1 = caffeine[var]
    group2 = vehicle[var]
    
    # Descriptive stats
    n1, n2 = len(group1), len(group2)
    m1, m2 = group1.mean(), group2.mean()
    sem1, sem2 = stats.sem(group1), stats.sem(group2)
    
    # Levene's test for equality of variance
    levene_stat, levene_p = stats.levene(group1, group2)
    equal_var = levene_p > 0.05
    
    # T-test
    t_stat, p_val = stats.ttest_ind(group1, group2, equal_var=equal_var)
    
    # Degrees of freedom
    if equal_var:
        df_val = n1 + n2 - 2
    else:
        # Welch-Satterthwaite equation for df
        v1, v2 = np.var(group1, ddof=1), np.var(group2, ddof=1)
        df_val = (v1/n1 + v2/n2)**2 / ((v1/n1)**2/(n1-1) + (v2/n2)**2/(n2-1))

    results[var] = {
        'mean_caffeine': m1,
        'sem_caffeine': sem1,
        'mean_vehicle': m2,
        'sem_vehicle': sem2,
        't_val': t_stat,
        'p_val': p_val,
        'df': df_val,
        'equal_var': equal_var
    }
    
    print(f"\nVariable: {var}")
    print(f"Caffeine: Mean={m1:.4f}, SEM={sem1:.4f}, N={n1}")
    print(f"Vehicle:  Mean={m2:.4f}, SEM={sem2:.4f}, N={n2}")
    print(f"Levene p={levene_p:.4f} (Equal Var assumed: {equal_var})")
    print(f"T-test: t={t_stat:.4f}, p={p_val:.4f}, df={df_val:.4f}")

# Plotting for Cell Count (Part B)
plt.figure(figsize=(6, 6))
means = [results['Cell_Count']['mean_caffeine'], results['Cell_Count']['mean_vehicle']]
sems = [results['Cell_Count']['sem_caffeine'], results['Cell_Count']['sem_vehicle']]
labels = ['Caffeine', 'Vehicle']

x_pos = np.arange(len(labels))
bars = plt.bar(x_pos, means, yerr=sems, align='center', alpha=0.7, ecolor='black', capsize=10, color=['blue', 'gray'])
plt.ylabel('Cell Count')
plt.xticks(x_pos, labels)
plt.title('Effect of Caffeine on Total Cell Count')

# Add significance asterisk if p < 0.05
p_val_cell = results['Cell_Count']['p_val']
if p_val_cell < 0.05:
    max_height = max(means) + max(sems)
    plt.plot([0, 0, 1, 1], [max_height+1, max_height+2, max_height+2, max_height+1], 'k-', lw=1.5)
    plt.text(0.5, max_height+2.5, '*', ha='center', va='bottom', fontsize=20)

plt.tight_layout()
plt.savefig('/workspace/cell_count_plot.png')
print("\nPlot saved to /workspace/cell_count_plot.png")
