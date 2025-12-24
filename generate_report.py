#!/usr/bin/env python3
"""Generate report and charts for Test 2 (8 SSDs) AB test results."""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

# Configuration
RESULTS_DIR = '/sata7/mahonem/ab-dataproc/mahone-dataproc-1224-formal-ab-4w8e-mtread20-8ssd-results'
PREFIX = 'mahone-dataproc-1224-formal-ab-4w8e-mtread20-8ssd'

# Set style
plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams['font.size'] = 10
plt.rcParams['axes.titlesize'] = 12
plt.rcParams['axes.labelsize'] = 10

def get_times(df):
    """Extract Power Test Time and Total Time from CSV."""
    power = df[df['query'] == 'Power Test Time']['time/milliseconds'].values[0]
    total = df[df['query'] == 'Total Time']['time/milliseconds'].values[0]
    return power, total

def get_query_times(df):
    """Extract only query times (exclude metadata rows)."""
    return df[df['query'].str.startswith('query')].copy()

# Load data
test2 = pd.read_csv(f'{RESULTS_DIR}/{PREFIX}-test-2.csv')
test3 = pd.read_csv(f'{RESULTS_DIR}/{PREFIX}-test-3.csv')
baseline2 = pd.read_csv(f'{RESULTS_DIR}/{PREFIX}-baseline-2.csv')
baseline3 = pd.read_csv(f'{RESULTS_DIR}/{PREFIX}-baseline-3.csv')

# Get times
test2_power, test2_total = get_times(test2)
test3_power, test3_total = get_times(test3)
baseline2_power, baseline2_total = get_times(baseline2)
baseline3_power, baseline3_total = get_times(baseline3)

# Calculate averages
test_avg_power = (test2_power + test3_power) / 2
test_avg_total = (test2_total + test3_total) / 2
baseline_avg_power = (baseline2_power + baseline3_power) / 2
baseline_avg_total = (baseline2_total + baseline3_total) / 2

# Calculate diffs
power_diff = (test_avg_power - baseline_avg_power) / baseline_avg_power * 100
total_diff = (test_avg_total - baseline_avg_total) / baseline_avg_total * 100

# ============== Chart 1: Overall Time Comparison ==============
fig, ax = plt.subplots(figsize=(10, 6))

x = np.arange(2)
width = 0.35

test_times = [test_avg_power/1000, test_avg_total/1000]
baseline_times = [baseline_avg_power/1000, baseline_avg_total/1000]

bars1 = ax.bar(x - width/2, baseline_times, width, label='Baseline (main)', color='#5470c6')
bars2 = ax.bar(x + width/2, test_times, width, label='Test (optimize_nds_more)', color='#91cc75')

ax.set_ylabel('Time (seconds)')
ax.set_title('Test 2 (8 SSDs): Overall Time Comparison\n(Average of Run 2 & Run 3)')
ax.set_xticks(x)
ax.set_xticklabels(['Power Test Time', 'Total Time'])
ax.legend()

# Add value labels
for bar in bars1:
    height = bar.get_height()
    ax.annotate(f'{height:.1f}s',
                xy=(bar.get_x() + bar.get_width()/2, height),
                xytext=(0, 3), textcoords="offset points",
                ha='center', va='bottom', fontsize=9)

for bar in bars2:
    height = bar.get_height()
    ax.annotate(f'{height:.1f}s',
                xy=(bar.get_x() + bar.get_width()/2, height),
                xytext=(0, 3), textcoords="offset points",
                ha='center', va='bottom', fontsize=9)

# Add diff annotations
ax.annotate(f'{power_diff:+.1f}%', xy=(0, max(test_times[0], baseline_times[0]) + 50),
            ha='center', fontsize=11, color='green' if power_diff < 0 else 'red', fontweight='bold')
ax.annotate(f'{total_diff:+.1f}%', xy=(1, max(test_times[1], baseline_times[1]) + 50),
            ha='center', fontsize=11, color='green' if total_diff < 0 else 'red', fontweight='bold')

plt.tight_layout()
plt.savefig(f'{RESULTS_DIR}/chart_overall_time.png', dpi=150)
plt.close()
print('Generated: chart_overall_time.png')

# ============== Chart 2: Per-Run Comparison ==============
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Power Test Time
runs = ['Run 2', 'Run 3', 'Average']
test_powers = [test2_power/1000, test3_power/1000, test_avg_power/1000]
baseline_powers = [baseline2_power/1000, baseline3_power/1000, baseline_avg_power/1000]

x = np.arange(len(runs))
axes[0].bar(x - width/2, baseline_powers, width, label='Baseline', color='#5470c6')
axes[0].bar(x + width/2, test_powers, width, label='Test', color='#91cc75')
axes[0].set_ylabel('Time (seconds)')
axes[0].set_title('Power Test Time by Run')
axes[0].set_xticks(x)
axes[0].set_xticklabels(runs)
axes[0].legend()

# Total Time
test_totals = [test2_total/1000, test3_total/1000, test_avg_total/1000]
baseline_totals = [baseline2_total/1000, baseline3_total/1000, baseline_avg_total/1000]

axes[1].bar(x - width/2, baseline_totals, width, label='Baseline', color='#5470c6')
axes[1].bar(x + width/2, test_totals, width, label='Test', color='#91cc75')
axes[1].set_ylabel('Time (seconds)')
axes[1].set_title('Total Time by Run')
axes[1].set_xticks(x)
axes[1].set_xticklabels(runs)
axes[1].legend()

plt.tight_layout()
plt.savefig(f'{RESULTS_DIR}/chart_per_run.png', dpi=150)
plt.close()
print('Generated: chart_per_run.png')

# ============== Chart 3: Query-Level Comparison ==============
# Merge test and baseline query data (average of run 2 and run 3)
test2_q = get_query_times(test2).rename(columns={'time/milliseconds': 'test2'})
test3_q = get_query_times(test3).rename(columns={'time/milliseconds': 'test3'})
baseline2_q = get_query_times(baseline2).rename(columns={'time/milliseconds': 'baseline2'})
baseline3_q = get_query_times(baseline3).rename(columns={'time/milliseconds': 'baseline3'})

merged = test2_q[['query', 'test2']].merge(test3_q[['query', 'test3']], on='query')
merged = merged.merge(baseline2_q[['query', 'baseline2']], on='query')
merged = merged.merge(baseline3_q[['query', 'baseline3']], on='query')

merged['test_avg'] = (merged['test2'] + merged['test3']) / 2
merged['baseline_avg'] = (merged['baseline2'] + merged['baseline3']) / 2
merged['diff_pct'] = ((merged['test_avg'] - merged['baseline_avg']) / merged['baseline_avg'] * 100)
merged['diff_ms'] = merged['test_avg'] - merged['baseline_avg']

# Sort by diff percentage
merged_sorted = merged.sort_values('diff_pct')

# Top improved and regressed
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Top 15 improved
top_improved = merged_sorted.head(15)
colors = ['#91cc75'] * len(top_improved)
axes[0].barh(top_improved['query'], top_improved['diff_pct'], color=colors)
axes[0].set_xlabel('Improvement %')
axes[0].set_title('Top 15 Improved Queries (Test faster)')
axes[0].invert_yaxis()

# Top 15 regressed
top_regressed = merged_sorted.tail(15).iloc[::-1]
colors = ['#ee6666'] * len(top_regressed)
axes[1].barh(top_regressed['query'], top_regressed['diff_pct'], color=colors)
axes[1].set_xlabel('Regression %')
axes[1].set_title('Top 15 Regressed Queries (Test slower)')
axes[1].invert_yaxis()

plt.tight_layout()
plt.savefig(f'{RESULTS_DIR}/chart_query_diff.png', dpi=150)
plt.close()
print('Generated: chart_query_diff.png')

# ============== Chart 4: Query Time Distribution ==============
fig, ax = plt.subplots(figsize=(10, 6))

ax.scatter(merged['baseline_avg']/1000, merged['test_avg']/1000, alpha=0.6, s=50)

# Add diagonal line (y=x)
max_val = max(merged['baseline_avg'].max(), merged['test_avg'].max()) / 1000
ax.plot([0, max_val], [0, max_val], 'r--', label='y=x (no change)', alpha=0.7)

ax.set_xlabel('Baseline Time (seconds)')
ax.set_ylabel('Test Time (seconds)')
ax.set_title('Query Time: Test vs Baseline\n(Points below line = Test faster)')
ax.legend()
ax.set_xlim(0, max_val * 1.05)
ax.set_ylim(0, max_val * 1.05)

plt.tight_layout()
plt.savefig(f'{RESULTS_DIR}/chart_scatter.png', dpi=150)
plt.close()
print('Generated: chart_scatter.png')

# ============== Generate Report ==============
improved_count = len(merged[merged['diff_pct'] < 0])
regressed_count = len(merged[merged['diff_pct'] > 0])

report = f"""# AB Test Report: Test 2 (8 SSDs)

**Experiment**: mahone-dataproc-1224-formal-ab-4w8e-mtread20-8ssd  
**Date**: 2025-12-24  
**Generated**: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}

---

## 1. Cluster Configuration

| Parameter | Value |
|-----------|-------|
| Platform | Google Cloud Dataproc |
| Region | us-central1 |
| Workers | 4 |
| Worker Machine Type | n1-standard-32 |
| GPUs per Worker | 2x NVIDIA Tesla T4 |
| SSDs per Worker | **8** |
| Master Machine Type | n1-standard-16 |

## 2. Spark Configuration

| Parameter | Value |
|-----------|-------|
| spark.executor.instances | 8 |
| spark.executor.cores | 16 |
| spark.executor.memory | 16G |
| spark.executor.memoryOverhead | 16G |
| spark.driver.memory | 50G |
| spark.rapids.sql.concurrentGpuTasks | 2 |
| spark.rapids.sql.multiThreadedRead.numThreads | **20** |
| spark.rapids.shuffle.mode | MULTITHREADED |
| spark.rapids.filecache.enabled | true |
| spark.rapids.memory.pinnedPool.size | 8g |

## 3. Test Methodology

| Item | Description |
|------|-------------|
| Benchmark | NDS (TPC-DS derived), SF3000 |
| Queries | 103 |
| Runs per Config | 3 (first run discarded as warmup) |
| Valid Runs | Run 2 and Run 3 |
| Comparison Method | Average of Run 2 and Run 3 |

### JAR Versions

| Config | Branch | Commit |
|--------|--------|--------|
| Baseline | main | e95ea4c7d |
| Test | 250923_optimize_nds_more | 7c8356593 |

## 4. Results Summary

### Overall Performance

| Metric | Baseline Avg | Test Avg | Difference |
|--------|--------------|----------|------------|
| **Power Test Time** | {baseline_avg_power/1000:.2f}s | {test_avg_power/1000:.2f}s | **{power_diff:+.2f}%** |
| **Total Time** | {baseline_avg_total/1000:.2f}s | {test_avg_total/1000:.2f}s | **{total_diff:+.2f}%** |

### Per-Run Details

| Run | Baseline Power | Test Power | Baseline Total | Test Total |
|-----|----------------|------------|----------------|------------|
| Run 2 | {baseline2_power/1000:.2f}s | {test2_power/1000:.2f}s | {baseline2_total/1000:.2f}s | {test2_total/1000:.2f}s |
| Run 3 | {baseline3_power/1000:.2f}s | {test3_power/1000:.2f}s | {baseline3_total/1000:.2f}s | {test3_total/1000:.2f}s |
| **Average** | **{baseline_avg_power/1000:.2f}s** | **{test_avg_power/1000:.2f}s** | **{baseline_avg_total/1000:.2f}s** | **{test_avg_total/1000:.2f}s** |

### Query-Level Statistics

| Metric | Count |
|--------|-------|
| Total Queries | {len(merged)} |
| Improved (Test faster) | {improved_count} |
| Regressed (Test slower) | {regressed_count} |

## 5. Charts

### Overall Time Comparison
![Overall Time](chart_overall_time.png)

### Per-Run Comparison
![Per Run](chart_per_run.png)

### Query-Level Differences
![Query Diff](chart_query_diff.png)

### Query Time Scatter Plot
![Scatter](chart_scatter.png)

## 6. Top Improved Queries

| Query | Baseline (ms) | Test (ms) | Diff (ms) | Diff % |
|-------|---------------|-----------|-----------|--------|
"""

for _, row in merged_sorted.head(10).iterrows():
    report += f"| {row['query']} | {row['baseline_avg']:.0f} | {row['test_avg']:.0f} | {row['diff_ms']:.0f} | {row['diff_pct']:.1f}% |\n"

report += f"""
## 7. Top Regressed Queries

| Query | Baseline (ms) | Test (ms) | Diff (ms) | Diff % |
|-------|---------------|-----------|-----------|--------|
"""

for _, row in merged_sorted.tail(10).iloc[::-1].iterrows():
    report += f"| {row['query']} | {row['baseline_avg']:.0f} | {row['test_avg']:.0f} | {row['diff_ms']:.0f} | {row['diff_pct']:.1f}% |\n"

report += """
---

## Conclusion

The **Test** configuration (branch: 250923_optimize_nds_more) shows an overall improvement of approximately **{:.1f}%** in Power Test Time compared to the **Baseline** (main branch).

""".format(abs(power_diff))

with open(f'{RESULTS_DIR}/REPORT.md', 'w') as f:
    f.write(report)

print('Generated: REPORT.md')
print('\nDone!')

