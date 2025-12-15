# Practice Exam Question 4: Statistical Analysis of Dataset 3
## Effect of Caffeine on Neuron Dendritic Spine Characteristics in Hippocampus

---

## **QUESTION 4-A: T-Test for Cell Count**

### Answer:

**Test:** Independent samples t-test (two-tailed)

**Df:** 45

**Value:** t = -0.64

**P value:** 0.525

**Mean and Standard Error:**
- **Caffeine group:** Mean = 99.33, SD = 2.76, SEM = 0.56, n = 24
- **Vehicle group:** Mean = 99.87, SD = 2.97, SEM = 0.62, n = 23

**Conclusion:** Caffeine did NOT have a significant effect on cell count in the hippocampus. The difference between caffeine-treated neurons (M = 99.33) and vehicle control neurons (M = 99.87) was not statistically significant (p = 0.525, p > 0.05).

### Explanation:
An independent samples t-test was used because we are comparing two independent groups (caffeine vs. vehicle) on a continuous dependent variable (cell count). This test is appropriate for:
- Between-subjects design (different neurons in each group)
- Continuous dependent variable
- Two groups being compared
- Normally distributed data (or large enough sample sizes to invoke Central Limit Theorem)

---

## **QUESTION 4-B: Bar Graph**

A bar graph has been generated and saved as `cell_count_bar_graph.png` showing the mean cell count for both caffeine and vehicle groups with error bars representing standard error of the mean (SEM).

**Key features of the graph:**
- X-axis: Treatment Group (Caffeine, Vehicle)
- Y-axis: Cell Count (mean ± SEM)
- Error bars show standard error of the mean
- No asterisk is shown because p > 0.05 (not significant)

---

## **QUESTION 4-C: Comparison of Spine Types**

### Summary Table:

|                        | **Thin Spines** | **Mushroom Spines** | **Stubby Spines** |
|------------------------|-----------------|---------------------|-------------------|
| **Degrees of freedom** | 45              | 45                  | 45                |
| **t value**            | 0.67            | -0.75               | -1.36             |
| **p value**            | 0.504           | 0.459               | 0.182             |

### Detailed Results:

#### **Thin Spines:**
- Caffeine mean: 247.12
- Vehicle mean: 244.74
- t(45) = 0.67, p = 0.504
- **Conclusion:** Caffeine had NO significant effect on thin spine density

#### **Mushroom Spines:**
- Caffeine mean: 98.21
- Vehicle mean: 99.35
- t(45) = -0.75, p = 0.459
- **Conclusion:** Caffeine had NO significant effect on mushroom spine density

#### **Stubby Spines:**
- Caffeine mean: 85.92
- Vehicle mean: 90.57
- t(45) = -1.36, p = 0.182
- **Conclusion:** Caffeine had NO significant effect on stubby spine density

---

## **QUESTION 4-D: Proper Research Article Format**

### Reporting the findings in proper APA format:

**For Question 4-A (Cell Count):**

"Caffeine treatment did not significantly affect neuronal cell count in the hippocampus (t(45) = -0.64, p = 0.525)."

**For Question 4-C (Spine Types):**

"Independent samples t-tests revealed no significant differences between caffeine-treated and vehicle control groups across all spine morphologies. Specifically, caffeine treatment did not significantly affect thin spine density (t(45) = 0.67, p = 0.504), mushroom spine density (t(45) = -0.75, p = 0.459), or stubby spine density (t(45) = -1.36, p = 0.182)."

**Alternative single-sentence format for each:**

1. Cell Count: t(45) = -0.64, p = 0.525
2. Thin Spines: t(45) = 0.67, p = 0.504
3. Mushroom Spines: t(45) = -0.75, p = 0.459
4. Stubby Spines: t(45) = -1.36, p = 0.182

---

## **Summary of Findings**

All statistical tests (independent samples t-tests) revealed no significant effects of caffeine treatment on any of the measured dependent variables:
- Cell count
- Thin spine density
- Mushroom spine density
- Stubby spine density

All p-values were greater than the conventional alpha level of 0.05, indicating that we fail to reject the null hypothesis for each comparison. This suggests that, in this experiment, caffeine administration did not produce measurable effects on neuronal dendrite characteristics in the hippocampus compared to vehicle control.
