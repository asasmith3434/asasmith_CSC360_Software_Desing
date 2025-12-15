"""
Practice Exam Question 4: T-Tests Analysis
Dataset 3: Effect of caffeine or vehicle control on neuron dendritic spine characteristics
"""

import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

# Dataset 3 from the image
data = {
    'caffeine': {
        'cell_count': [100, 100, 100, 103, 101, 102, 102, 99, 100, 100, 103, 101, 102, 102, 89, 100, 100, 98, 98, 100, 94, 99, 101, 99, 100, 103, 98, 103],
        'thin_spines': [230, 222, 232, 234, 234, 244, 245, 245, 245, 254, 254, 254, 255, 256, 256, 256, 256, 257, 257, 265, 265, 265, 266, 266, 230, 221, 230, 230],
        'mushroom_spines': [94, 106, 96, 97, 100, 101, 98, 80, 101, 99, 80, 103, 101, 100, 101, 102, 99, 100, 99, 103, 99, 103, 100, 100, 101, 100, 99, 103],
        'stubby_spines': [115, 99, 90, 100, 101, 85, 84, 86, 84, 82, 86, 82, 79, 86, 77, 70, 69, 86, 77, 80, 88, 78, 77, 69, 70, 115, 100, 100]
    },
    'vehicle': {
        'cell_count': [98, 99, 99, 101, 100, 101, 103, 89, 99, 101, 106, 106, 100, 101, 101, 96, 99, 99, 100, 103, 101, 102, 101, 102],
        'thin_spines': [221, 230, 230, 232, 231, 232, 232, 232, 234, 240, 244, 250, 243, 244, 245, 245, 247, 254, 255, 256, 257, 266, 257, 266],
        'mushroom_spines': [100, 99, 103, 100, 99, 100, 100, 100, 100, 102, 99, 100, 99, 80, 84, 100, 100, 101, 101, 101, 100, 101, 100, 101],
        'stubby_spines': [100, 98, 100, 95, 99, 96, 97, 97, 96, 97, 99, 96, 88, 85, 84, 85, 88, 90, 70, 79, 70, 80, 84, 80]
    }
}

def calculate_stats(group1, group2, var_name):
    """Calculate t-test statistics for two independent groups"""
    n1, n2 = len(group1), len(group2)
    mean1, mean2 = np.mean(group1), np.mean(group2)
    std1, std2 = np.std(group1, ddof=1), np.std(group2, ddof=1)
    sem1, sem2 = stats.sem(group1), stats.sem(group2)
    
    # Independent samples t-test (two-tailed)
    t_stat, p_value = stats.ttest_ind(group1, group2)
    
    # Degrees of freedom for independent t-test
    df = n1 + n2 - 2
    
    return {
        'variable': var_name,
        'n_caffeine': n1,
        'n_vehicle': n2,
        'mean_caffeine': mean1,
        'mean_vehicle': mean2,
        'std_caffeine': std1,
        'std_vehicle': std2,
        'sem_caffeine': sem1,
        'sem_vehicle': sem2,
        'df': df,
        't_value': t_stat,
        'p_value': p_value
    }

print("="*80)
print("QUESTION 4: T-TESTS ANALYSIS - DATASET 3")
print("Effect of Caffeine vs Vehicle on Neuron Dendritic Spine Characteristics")
print("="*80)

# ============================================================================
# PART A: Cell Count Analysis
# ============================================================================
print("\n" + "="*80)
print("PART A: Effect of Caffeine on Cell Count")
print("="*80)

cell_stats = calculate_stats(
    data['caffeine']['cell_count'],
    data['vehicle']['cell_count'],
    'Cell Count'
)

print(f"\nTest: Independent Samples t-test (two-tailed)")
print(f"Df: {cell_stats['df']}")
print(f"t value: {cell_stats['t_value']:.4f}")
print(f"P value: {cell_stats['p_value']:.4f}")
print(f"\nCaffeine Group (n={cell_stats['n_caffeine']}):")
print(f"  Mean: {cell_stats['mean_caffeine']:.2f}")
print(f"  Standard Deviation: {cell_stats['std_caffeine']:.2f}")
print(f"  Standard Error of Mean (SEM): {cell_stats['sem_caffeine']:.2f}")
print(f"\nVehicle Group (n={cell_stats['n_vehicle']}):")
print(f"  Mean: {cell_stats['mean_vehicle']:.2f}")
print(f"  Standard Deviation: {cell_stats['std_vehicle']:.2f}")
print(f"  Standard Error of Mean (SEM): {cell_stats['sem_vehicle']:.2f}")

alpha = 0.05
if cell_stats['p_value'] < alpha:
    conclusion = f"Caffeine significantly affected cell count compared to vehicle control (p < 0.05)."
    significant_cell = True
else:
    conclusion = f"Caffeine did NOT significantly affect cell count compared to vehicle control (p > 0.05). We fail to reject the null hypothesis."
    significant_cell = False

print(f"\nConclusion: {conclusion}")

# ============================================================================
# PART B: Bar Graph with Error Bars
# ============================================================================
print("\n" + "="*80)
print("PART B: Generating Bar Graph for Cell Count")
print("="*80)

fig, ax = plt.subplots(figsize=(8, 6))

groups = ['Caffeine', 'Vehicle']
means = [cell_stats['mean_caffeine'], cell_stats['mean_vehicle']]
sems = [cell_stats['sem_caffeine'], cell_stats['sem_vehicle']]

bars = ax.bar(groups, means, color=['#4CAF50', '#2196F3'], edgecolor='black', linewidth=1.5)
ax.errorbar(groups, means, yerr=sems, fmt='none', color='black', capsize=5, capthick=2, elinewidth=2)

# Add significance asterisk if significant
if significant_cell:
    max_height = max(means) + max(sems)
    ax.text(0, max_height + 1, '*', ha='center', va='bottom', fontsize=20, fontweight='bold')

ax.set_ylabel('Cell Count', fontsize=12, fontweight='bold')
ax.set_xlabel('Treatment Group', fontsize=12, fontweight='bold')
ax.set_title('Effect of Caffeine on Cell Count', fontsize=14, fontweight='bold')
ax.set_ylim(0, max(means) + max(sems) + 10)

# Add error bar label
ax.text(0.95, 0.95, 'Error bars = SEM', transform=ax.transAxes, 
        ha='right', va='top', fontsize=10, style='italic')

plt.tight_layout()
plt.savefig('/workspace/cell_count_bar_graph.png', dpi=150, bbox_inches='tight')
print("Bar graph saved as 'cell_count_bar_graph.png'")

# ============================================================================
# PART C: Compare Effect of Caffeine on Thin, Mushroom, and Stubby Spines
# ============================================================================
print("\n" + "="*80)
print("PART C: Effect of Caffeine on Spine Types")
print("="*80)

spine_types = ['thin_spines', 'mushroom_spines', 'stubby_spines']
spine_labels = ['Thin Spines', 'Mushroom Spines', 'Stubby Spines']

results = {}
for spine, label in zip(spine_types, spine_labels):
    results[spine] = calculate_stats(
        data['caffeine'][spine],
        data['vehicle'][spine],
        label
    )

print("\n" + "-"*80)
print(f"{'Measure':<25} {'Thin Spines':<20} {'Mushroom Spines':<20} {'Stubby Spines':<20}")
print("-"*80)

print(f"{'Degrees of freedom':<25} {results['thin_spines']['df']:<20} {results['mushroom_spines']['df']:<20} {results['stubby_spines']['df']:<20}")
print(f"{'t value':<25} {results['thin_spines']['t_value']:<20.4f} {results['mushroom_spines']['t_value']:<20.4f} {results['stubby_spines']['t_value']:<20.4f}")
print(f"{'p value':<25} {results['thin_spines']['p_value']:<20.4f} {results['mushroom_spines']['p_value']:<20.4f} {results['stubby_spines']['p_value']:<20.4f}")

print("-"*80)

# Conclusions
print("\nConclusions:")
for spine, label in zip(spine_types, spine_labels):
    r = results[spine]
    if r['p_value'] < 0.05:
        sig = "SIGNIFICANT"
        direction = "higher" if r['mean_caffeine'] > r['mean_vehicle'] else "lower"
        print(f"  {label}: {sig} - Caffeine group had {direction} values than vehicle (p = {r['p_value']:.4f})")
    else:
        print(f"  {label}: NOT SIGNIFICANT - No significant difference between groups (p = {r['p_value']:.4f})")

# ============================================================================
# PART D: Proper Reporting Format for Research Article
# ============================================================================
print("\n" + "="*80)
print("PART D: Proper Reporting Format for Research Article")
print("="*80)

print("\n1. Cell Count:")
print(f"   An independent samples t-test revealed that caffeine treatment did not significantly")
print(f"   affect cell count compared to vehicle control, t({cell_stats['df']}) = {cell_stats['t_value']:.2f}, p = {cell_stats['p_value']:.3f}.")

for spine, label in zip(spine_types, spine_labels):
    r = results[spine]
    sig_text = "significantly" if r['p_value'] < 0.05 else "did not significantly"
    print(f"\n2. {label}:")
    print(f"   An independent samples t-test revealed that caffeine treatment {sig_text}")
    print(f"   affect {label.lower()} compared to vehicle control, t({r['df']}) = {r['t_value']:.2f}, p = {r['p_value']:.3f}.")

# Create a summary table figure
print("\n" + "="*80)
print("Creating Summary Table Figure...")
print("="*80)

fig2, ax2 = plt.subplots(figsize=(10, 4))
ax2.axis('off')

# Table data
table_data = [
    ['Degrees of freedom', str(results['thin_spines']['df']), str(results['mushroom_spines']['df']), str(results['stubby_spines']['df'])],
    ['t value', f"{results['thin_spines']['t_value']:.4f}", f"{results['mushroom_spines']['t_value']:.4f}", f"{results['stubby_spines']['t_value']:.4f}"],
    ['p value', f"{results['thin_spines']['p_value']:.4f}", f"{results['mushroom_spines']['p_value']:.4f}", f"{results['stubby_spines']['p_value']:.4f}"],
    ['', '', '', ''],
    ['Conclusion', 
     'Significant*' if results['thin_spines']['p_value'] < 0.05 else 'Not Significant',
     'Significant*' if results['mushroom_spines']['p_value'] < 0.05 else 'Not Significant',
     'Significant*' if results['stubby_spines']['p_value'] < 0.05 else 'Not Significant']
]

table = ax2.table(
    cellText=table_data,
    colLabels=['', 'Thin Spines', 'Mushroom Spines', 'Stubby Spines'],
    loc='center',
    cellLoc='center'
)
table.auto_set_font_size(False)
table.set_fontsize(11)
table.scale(1.2, 1.5)

plt.title('Part C: T-Test Results for Spine Types', fontsize=14, fontweight='bold', pad=20)
plt.tight_layout()
plt.savefig('/workspace/spine_types_table.png', dpi=150, bbox_inches='tight')
print("Summary table saved as 'spine_types_table.png'")

plt.show()

print("\n" + "="*80)
print("ANALYSIS COMPLETE")
print("="*80)
