# System Health Checker

A Python automation tool that scans your system and generates a health report covering CPU, memory, disk usage, and running processes.

## What it checks
- CPU usage — alerts if above 80%
- Memory usage — alerts if above 80%
- Disk usage — alerts if above 90%
- Number of running processes

## Requirements

Install the required library first:

```
pip install psutil
```

## How to run

```
python system_health.py
```

## Example output

```
=============================================
  SYSTEM HEALTH REPORT
  2026-06-25 22:55:01
=============================================
CPU Usage:    12%  [OK]
Memory Usage: 67%  (4.2 GB available)  [OK]
Disk Usage:   45%  (120.3 GB free)  [OK]
Running Processes: 183
---------------------------------------------
STATUS: All systems normal.
=============================================
```

## Why this matters

System health monitoring is a core skill in cybersecurity and IT operations. SOC analysts use tools like this to detect anomalies before they become incidents.
