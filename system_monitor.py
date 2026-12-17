import psutil
import time

# Lấy thông tin hệ thống
def get_system_info():
    # CPU
    cpu_used = psutil.cpu_percent(interval=0.1)
    cpu_idle = 100 - cpu_used

    # RAM
    memory = psutil.virtual_memory()

    ram_total = memory.total / (1024**3)
    ram_used = memory.used / (1024**3)
    ram_available = memory.available / (1024**3)
    ram_percent = memory.percent

    uptime = int(time.time() - psutil.boot_time())

    process_count = len(psutil.pids())

    system_info = {
        "cpu_used": cpu_used,
        "cpu_idle": cpu_idle,
        "ram_total": ram_total,
        "ram_used": ram_used,
        "ram_available": ram_available,
        "ram_percent": ram_percent,
        "uptime": uptime,
        "process_count": process_count
    }

    return system_info

