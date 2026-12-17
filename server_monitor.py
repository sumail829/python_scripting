
import psutil
import shutil


def check_cpu():
    cpu = psutil.cpu_percent(interval=1)
    print(cpu)
    print(f"CPU Usage: {cpu}%")

    if cpu > 80:
        print("WARNING: High CPU usage")
    else:
        print("CPU Status: Healthy")

def check_memory():
    memory = psutil.virtual_memory()
    print(memory)
    usage = memory.percent
    print(usage)
    print(f"Memory Usage: {usage}%")

    if usage > 85:
        print("WARNING: High Memory Usage")
    else:
        print("Memory Status: Healthy")

def check_disk():
    disk = shutil.disk_usage("/")
    print(disk)
    usage = (disk.used / disk.total) * 100
    print(usage)
    print(f"Disk Usage: {usage:.2f}%")

    if usage > 85:
        print("WARNING: Disk usage is high")
    else:
        print("Disk Status: Healthy")


def main():
    print("========== SERVER HEALTH CHECK ==========")

    check_cpu()
    print("----------------------------")

    check_memory()
    print("----------------------------")

    check_disk()

    print("========== CHECK COMPLETED ==============")


if __name__ == "__main__":
    main()
