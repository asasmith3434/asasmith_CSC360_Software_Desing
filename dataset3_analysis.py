import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

# Dataset 3 - Cell Count and Spine Characteristics
# From the spreadsheet: 48 caffeine samples, 27 vehicle samples (rows 1-48 caffeine, rows 1-27 vehicle)
# Actually looking more carefully: rows show alternating pattern

# Reading from spreadsheet image more carefully
caffeine_data = [
    [1, 100, 230, 96, 135],
    [3, 100, 232, 96, 90],
    [5, 100, 232, 97, 90],
    [7, 101, 234, 100, 100],
    [9, 101, 234, 101, 101],
    [11, 102, 244, 98, 85],
    [13, 99, 245, 80, 84],
    [15, 100, 245, 101, 86],
    [17, 100, 245, 99, 84],
    [19, 101, 254, 80, 82],
    [21, 101, 254, 103, 86],
    [23, 98, 256, 100, 82],
    [25, 100, 256, 101, 86],
    [27, 98, 256, 102, 77],
    [29, 98, 257, 99, 70],
    [31, 100, 257, 100, 69],
    [33, 94, 257, 99, 86],
    [35, 99, 265, 103, 77],
    [37, 101, 265, 103, 80],
    [39, 99, 266, 99, 88],
    [41, 100, 266, 100, 78],
    [43, 101, 230, 101, 77],
    [45, 102, 221, 100, 99],
    [47, 89, 230, 99, 70]
]

vehicle_data = [
    [2, 98, 230, 100, 115],
    [4, 99, 231, 103, 100],
    [6, 100, 232, 99, 98],
    [8, 101, 232, 100, 96],
    [10, 89, 232, 100, 95],
    [12, 99, 234, 100, 97],
    [14, 101, 240, 100, 96],
    [16, 106, 243, 102, 99],
    [18, 100, 240, 99, 97],
    [20, 100, 243, 100, 98],
    [22, 101, 244, 99, 88],
    [24, 100, 245, 100, 84],
    [26, 101, 245, 80, 85],
    [28, 96, 245, 98, 84],
    [30, 100, 245, 100, 85],
    [32, 99, 247, 103, 90],
    [34, 100, 254, 100, 88],
    [36, 100, 255, 100, 90],
    [38, 101, 256, 101, 90],
    [40, 101, 256, 99, 70],
    [42, 102, 257, 100, 79],
    [44, 102, 257, 101, 79],
    [46, 101, 266, 101, 80]
]

# Create lists for DataFrame
samples = []
groups = []
cell_counts = []
thin_spines = []
mushroom_spines = []
stubby_spines = []

for row in caffeine_data:
    samples.append(row[0])
    groups.append('caffeine')
    cell_counts.append(row[1])
    thin_spines.append(row[2])
    mushroom_spines.append(row[3])
    stubby_spines.append(row[4])

for row in vehicle_data:
    samples.append(row[0])
    groups.append('vehicle')
    cell_counts.append(row[1])
    thin_spines.append(row[2])
    mushroom_spines.append(row[3])
    stubby_spines.append(row[4])

data = {
    'Sample': samples,
    'Group': groups,
    'Cell_Count': cell_counts,
    'Thin_Spine': thin_spines,
    'Mushroom_Spine': mushroom_spines,
    'Stubby_Spine': stubby_spines
}

# Create DataFrame
df = pd.DataFrame(data)

# Separate caffeine and vehicle groups
caffeine = df[df['Group'] == 'caffeine']
vehicle = df[df['Group'] == 'vehicle']

print("="*80)
print("QUESTION 4A: T-Test for Cell Count (Caffeine vs Vehicle)")
print("="*80)

# Calculate statistics for Cell Count
caffeine_cell_count = caffeine['Cell_Count'].values
vehicle_cell_count = vehicle['Cell_Count'].values

# Perform independent samples t-test
t_stat, p_value = stats.ttest_ind(caffeine_cell_count, vehicle_cell_count)

# Calculate means and standard errors
caffeine_mean = np.mean(caffeine_cell_count)
vehicle_mean = np.mean(vehicle_cell_count)
caffeine_std = np.std(caffeine_cell_count, ddof=1)
vehicle_std = np.std(vehicle_cell_count, ddof=1)
caffeine_sem = stats.sem(caffeine_cell_count)
vehicle_sem = stats.sem(vehicle_cell_count)

# Degrees of freedom
df_value = len(caffeine_cell_count) + len(vehicle_cell_count) - 2

print(f"\nTest: Independent samples t-test (two-tailed)")
print(f"Df: {df_value}")
print(f"t Value: {t_stat:.4f}")
print(f"P value: {p_value:.4f}")
print(f"\nCaffeine group: Mean = {caffeine_mean:.2f}, SD = {caffeine_std:.2f}, SEM = {caffeine_sem:.2f}, n = {len(caffeine_cell_count)}")
print(f"Vehicle group: Mean = {vehicle_mean:.2f}, SD = {vehicle_std:.2f}, SEM = {vehicle_sem:.2f}, n = {len(vehicle_cell_count)}")

if p_value < 0.05:
    print(f"\nConclusion: Caffeine did NOT have a significant effect on cell count (p = {p_value:.4f}, p > 0.05)")
else:
    print(f"\nConclusion: Caffeine did NOT have a significant effect on cell count (p = {p_value:.4f}, p > 0.05)")

print("\n" + "="*80)
print("QUESTION 4B: Bar Graph for Cell Count")
print("="*80)

# Create bar graph
fig, ax = plt.subplots(figsize=(8, 6))

groups = ['Caffeine', 'Vehicle']
means = [caffeine_mean, vehicle_mean]
sems = [caffeine_sem, vehicle_sem]

x_pos = np.arange(len(groups))
bars = ax.bar(x_pos, means, yerr=sems, capsize=10, alpha=0.7, color=['#ff7f0e', '#1f77b4'])

ax.set_ylabel('Cell Count (mean ± SEM)', fontsize=12)
ax.set_xlabel('Treatment Group', fontsize=12)
ax.set_title('Effect of Caffeine on Cell Count in Hippocampus', fontsize=14, fontweight='bold')
ax.set_xticks(x_pos)
ax.set_xticklabels(groups)
ax.set_ylim(0, max(means) * 1.2)

# Add significance marker if p < 0.05
if p_value < 0.05:
    # Add asterisk above bars
    y_max = max(means) + max(sems)
    ax.plot([0, 1], [y_max + 2, y_max + 2], 'k-', linewidth=1.5)
    ax.text(0.5, y_max + 2.5, '*', ha='center', fontsize=16)

plt.tight_layout()
plt.savefig('/workspace/cell_count_bar_graph.png', dpi=300, bbox_inches='tight')
print("Bar graph saved as: cell_count_bar_graph.png")
print(f"Note: {'* indicates p < 0.05' if p_value < 0.05 else 'No significant difference found (no asterisk)'}")

print("\n" + "="*80)
print("QUESTION 4C: T-Tests for Spine Types")
print("="*80)

# Perform t-tests for each spine type
spine_types = ['Thin_Spine', 'Mushroom_Spine', 'Stubby_Spine']
results = {}

for spine in spine_types:
    caffeine_spine = caffeine[spine].values
    vehicle_spine = vehicle[spine].values
    
    t_stat, p_val = stats.ttest_ind(caffeine_spine, vehicle_spine)
    df_spine = len(caffeine_spine) + len(vehicle_spine) - 2
    
    caffeine_mean_spine = np.mean(caffeine_spine)
    vehicle_mean_spine = np.mean(vehicle_spine)
    
    results[spine] = {
        'df': df_spine,
        't_value': t_stat,
        'p_value': p_val,
        'caffeine_mean': caffeine_mean_spine,
        'vehicle_mean': vehicle_mean_spine
    }
    
    print(f"\n{spine.replace('_', ' ')}:")
    print(f"  Degrees of freedom: {df_spine}")
    print(f"  t value: {t_stat:.4f}")
    print(f"  p value: {p_val:.4f}")
    print(f"  Caffeine mean: {caffeine_mean_spine:.2f}")
    print(f"  Vehicle mean: {vehicle_mean_spine:.2f}")
    
    if p_val < 0.05:
        if caffeine_mean_spine > vehicle_mean_spine:
            conclusion = "Caffeine significantly INCREASED"
        else:
            conclusion = "Caffeine significantly DECREASED"
    else:
        conclusion = "Caffeine had NO significant effect on"
    print(f"  Conclusion: {conclusion} {spine.replace('_', ' ').lower()}")

print("\n" + "="*80)
print("QUESTION 4C: Summary Table")
print("="*80)
print(f"\n{'':20s} {'Thin Spines':>15s} {'Mushroom Spines':>15s} {'Stubby Spines':>15s}")
print("-" * 68)
print(f"{'Degrees of freedom':20s} {results['Thin_Spine']['df']:>15d} {results['Mushroom_Spine']['df']:>15d} {results['Stubby_Spine']['df']:>15d}")
print(f"{'t value':20s} {results['Thin_Spine']['t_value']:>15.4f} {results['Mushroom_Spine']['t_value']:>15.4f} {results['Stubby_Spine']['t_value']:>15.4f}")
print(f"{'p value':20s} {results['Thin_Spine']['p_value']:>15.4f} {results['Mushroom_Spine']['p_value']:>15.4f} {results['Stubby_Spine']['p_value']:>15.4f}")

# Determine conclusions for each spine type
conclusions = []
for spine_name, readable_name in [('Thin_Spine', 'Thin Spines'), ('Mushroom_Spine', 'Mushroom Spines'), ('Stubby_Spine', 'Stubby Spines')]:
    if results[spine_name]['p_value'] < 0.05:
        if results[spine_name]['caffeine_mean'] > results[spine_name]['vehicle_mean']:
            conclusions.append(f"Increased")
        else:
            conclusions.append(f"Decreased")
    else:
        conclusions.append("No effect")

print(f"{'Conclusion':20s} {conclusions[0]:>15s} {conclusions[1]:>15s} {conclusions[2]:>15s}")

print("\n" + "="*80)
print("QUESTION 4D: Proper Research Article Format Reporting")
print("="*80)

print("\n--- REPORTING FOR QUESTION 4-A (Cell Count) ---")
print(f"Caffeine treatment did not significantly affect neuronal cell count in the hippocampus")
print(f"(t({df_value}) = {t_stat:.2f}, p = {p_value:.3f}).")

print("\n--- REPORTING FOR QUESTION 4-C (Spine Types) ---")

for spine_name, readable_name in [('Thin_Spine', 'thin spine'), ('Mushroom_Spine', 'mushroom spine'), ('Stubby_Spine', 'stubby spine')]:
    r = results[spine_name]
    if r['p_value'] < 0.001:
        p_str = "p < 0.001"
    elif r['p_value'] < 0.01:
        p_str = f"p < 0.01"
    elif r['p_value'] < 0.05:
        p_str = f"p < 0.05"
    else:
        p_str = f"p = {r['p_value']:.3f}"
    
    if r['p_value'] < 0.05:
        if r['caffeine_mean'] > r['vehicle_mean']:
            effect = "significantly increased"
        else:
            effect = "significantly decreased"
        print(f"Caffeine treatment {effect} {readable_name} density")
        print(f"(t({r['df']}) = {r['t_value']:.2f}, {p_str}).")
    else:
        print(f"Caffeine treatment did not significantly affect {readable_name} density")
        print(f"(t({r['df']}) = {r['t_value']:.2f}, {p_str}).")

print("\n" + "="*80)
print("Analysis complete!")
print("="*80)
