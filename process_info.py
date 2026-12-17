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
                "state": proc.status(),
                "priority": proc.nice(),
                "cpu": proc.memory_info().rss / (1024*1024),
                "command": " ".join(proc.cmdline())
            }
            processes.append(process)
    
    return processes
