import psutil
import time

def get_processes():
    processes = []
    # Bước 1: Khởi tạo đo CPU
    process_list = []
    for proc in psutil.process_iter():
        try:
            proc.cpu_percent()
            process_list.append(proc)
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            continue

    time.sleep(0.1)

    # Bước 2: Lấy thông tin (chỉ 1 lớp try...except gọn gàng)
    for proc in process_list:
        try:
            with proc.oneshot():
                processes.append({
                    "pid": proc.pid,
                    "ppid": proc.ppid(),
                    "name": proc.name(),
                    "user": proc.username(),
                    "status": proc.status(),
                    "priority": proc.nice(),
                    "cpu": proc.cpu_percent(),
                    "memory": proc.memory_info().rss / (1024 * 1024),
                    "command": " ".join(proc.cmdline()) or proc.name()
                })
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            continue

    return processes

# Lấy thông tin chi tiết process
def get_process_details(pid):
    try:
        pid = int(pid)
        if pid <= 0:
            return None

        proc = psutil.Process(pid)
        with proc.oneshot():
            return {
                "pid": proc.pid,
                "name": proc.name(),
                "status": proc.status(),
                "username": proc.username(),
                "ppid": proc.ppid(),
                "children_count": len(proc.children()),
                "num_threads": proc.num_threads(),
                "priority": proc.nice(),
                "memory_mb": proc.memory_info().rss / (1024 * 1024),
                "create_time": time.strftime(
                    "%Y-%m-%d %H:%M:%S", time.localtime(proc.create_time())
                ),
                "command": " ".join(proc.cmdline()) or proc.name()
            }
    except (ValueError, TypeError, psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
        return None