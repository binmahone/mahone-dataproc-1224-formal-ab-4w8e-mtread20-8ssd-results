# AB Test Report: Test 2 (8 SSDs)

**Experiment**: mahone-dataproc-1224-formal-ab-4w8e-mtread20-8ssd  
**Date**: 2025-12-24  
**Generated**: 2025-12-24 09:57:30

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
| **Power Test Time** | 1137.50s | 1038.50s | **-8.70%** |
| **Total Time** | 1203.49s | 1105.50s | **-8.14%** |

### Per-Run Details

| Run | Baseline Power | Test Power | Baseline Total | Test Total |
|-----|----------------|------------|----------------|------------|
| Run 2 | 1132.00s | 1037.00s | 1198.73s | 1103.56s |
| Run 3 | 1143.00s | 1040.00s | 1208.25s | 1107.45s |
| **Average** | **1137.50s** | **1038.50s** | **1203.49s** | **1105.50s** |

### Query-Level Statistics

| Metric | Count |
|--------|-------|
| Total Queries | 103 |
| Improved (Test faster) | 74 |
| Regressed (Test slower) | 29 |

## 5. Charts

### Overall Time Comparison
![Overall Time](chart_overall_time.png)

### Query Time Scatter Plot
![Scatter](chart_scatter.png)

## 6. Top Improved Queries

| Query | Baseline (ms) | Test (ms) | Diff (ms) | Diff % |
|-------|---------------|-----------|-----------|--------|
| query16 | 5480 | 2945 | -2536 | -46.3% |
| query3 | 2528 | 1494 | -1034 | -40.9% |
| query10 | 24409 | 14677 | -9732 | -39.9% |
| query50 | 46354 | 32556 | -13798 | -29.8% |
| query93 | 76923 | 56027 | -20896 | -27.2% |
| query89 | 4190 | 3114 | -1076 | -25.7% |
| query60 | 3229 | 2435 | -794 | -24.6% |
| query39_part2 | 4155 | 3164 | -990 | -23.8% |
| query20 | 1666 | 1282 | -384 | -23.1% |
| query79 | 3489 | 2720 | -770 | -22.1% |

## 7. Top Regressed Queries

| Query | Baseline (ms) | Test (ms) | Diff (ms) | Diff % |
|-------|---------------|-----------|-----------|--------|
| query63 | 3482 | 6188 | 2706 | 77.7% |
| query21 | 1186 | 1502 | 316 | 26.6% |
| query42 | 938 | 1092 | 154 | 16.4% |
| query47 | 5455 | 6148 | 694 | 12.7% |
| query13 | 4696 | 5260 | 564 | 12.0% |
| query77 | 2282 | 2551 | 268 | 11.8% |
| query24_part1 | 28084 | 31374 | 3290 | 11.7% |
| query27 | 3574 | 3968 | 393 | 11.0% |
| query24_part2 | 22582 | 24494 | 1912 | 8.5% |
| query98 | 3386 | 3658 | 273 | 8.1% |

---

## Conclusion

The **Test** configuration (branch: 250923_optimize_nds_more) shows an overall improvement of approximately **8.7%** in Power Test Time compared to the **Baseline** (main branch).

