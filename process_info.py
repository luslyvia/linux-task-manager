import psutil
import time

def get_processes():
    processes = []

    pids = psutil.pids()

    # Khởi tạo đo CPU cho từng process
    for pid in pids:
        if psutil.pid_exists(pid):
            proc = psutil.Process(pid)
            proc.cpu_percent()

    time.sleep(0.1)

    # Lấy thông tin từng process
    for pid in pids:
        if psutil.pid_exists(pid):
            proc = psutil.Process(pid)

            process = {
                "pid": pid,
                "ppid": proc.ppid(),
                "name": proc.name(),
                "user": proc.username(),
                "status": proc.status(),
                "priority": proc.nice(),
                "cpu": proc.cpu_percent(),
                "memory": proc.memory_info().rss / (1024*1024),
                "command": " ".join(proc.cmdline())
            }
            processes.append(process)
    
    return processes

# Lấy thông tin chi tiết process
def get_process_details(pid):
    if pid <= 0:
        return None

    if not psutil.pid_exists(pid):
        return None

    proc = psutil.Process(pid)

    details = {
        "pid": proc.pid,
        "name": proc.name(),
        "status": proc.status(),
        "username": proc.username(),
        "ppid": proc.ppid(),
        "children_count": len(proc.children()),
        "num_threads": proc.num_threads(),
        "priority": proc.nice(),
        "memory_mb": proc.memory_info().rss / (1024*1024),
        "create_time": time.strftime(
            "%Y-%m-%d %H:%M:%S", time.localtime(proc.create_time())
        ),
        "command": " ".join(proc.cmdline())
    }

    return details
