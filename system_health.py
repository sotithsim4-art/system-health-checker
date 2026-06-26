import psutil
import datetime

def check_cpu():
    usage = psutil.cpu_percent(interval=1)
    status = "OK" if usage < 80 else "WARNING"
    print(f"CPU Usage:    {usage}%  [{status}]")
    return usage

def check_memory():
    mem = psutil.virtual_memory()
    usage = mem.percent
    available = round(mem.available / (1024 ** 3), 2)
    status = "OK" if usage < 80 else "WARNING"
    print(f"Memory Usage: {usage}%  ({available} GB available)  [{status}]")
    return usage

def check_disk():
    disk = psutil.disk_usage('/')
    usage = disk.percent
    free = round(disk.free / (1024 ** 3), 2)
    status = "OK" if usage < 90 else "WARNING"
    print(f"Disk Usage:   {usage}%  ({free} GB free)  [{status}]")
    return usage

def check_processes():
    count = len(psutil.pids())
    print(f"Running Processes: {count}")
    return count

def run_report():
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("=" * 45)
    print(f"  SYSTEM HEALTH REPORT")
    print(f"  {now}")
    print("=" * 45)

    cpu = check_cpu()
    mem = check_memory()
    disk = check_disk()
    procs = check_processes()

    print("-" * 45)

    warnings = []
    if cpu >= 80:
        warnings.append("High CPU usage detected")
    if mem >= 80:
        warnings.append("High memory usage detected")
    if disk >= 90:
        warnings.append("Low disk space detected")

    if warnings:
        print("ALERTS:")
        for w in warnings:
            print(f"  ⚠  {w}")
    else:
        print("STATUS: All systems normal.")

    print("=" * 45)

run_report()
