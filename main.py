"""CLI entry point for Linux Process Manager."""

from process_info import get_processes, get_process_details
from system_monitor import get_system_info
from process_search_sort import (
    search_processes,
    sort_processes,
    filter_processes,
)
from process_tree import show_tree
from process_control import suspend, resume, terminate, kill


MENU = """
========== LINUX PROCESS MANAGER ==========

1. Display All Processes
2. Search Process
3. Sort Processes
4. Filter Processes
5. View Process Details
6. Suspend Process
7. Resume Process
8. Terminate Process
9. Kill Process
10. System Information
11. Process Tree

0. Exit
"""


def _format_value(value, suffix=""):
    if value is None:
        return "N/A"
    if isinstance(value, float):
        return f"{value:.2f}{suffix}"
    return f"{value}{suffix}"


def display_processes(processes):
    """Display process rows in a compact table."""
    if not processes:
        print("\\nNo processes found.")
        return

    headers = ["PID", "PPID", "NAME", "USER", "STATUS", "CPU %", "RAM MB", "NICE"]
    rows = []
    for p in processes:
        rows.append([
            str(p.get("pid") if p.get("pid") is not None else "N/A"),
            str(p.get("ppid") if p.get("ppid") is not None else "N/A"),
            str(p.get("name") or "N/A")[:22],
            str(p.get("user") or "N/A")[:14],
            str(p.get("status") or "N/A")[:14],
            _format_value(p.get("cpu")),
            _format_value(p.get("memory")),
            str(p.get("priority") if p.get("priority") is not None else "N/A"),
        ])

    widths = [
        max(len(headers[i]), *(len(row[i]) for row in rows))
        for i in range(len(headers))
    ]
    line = "-+-".join("-" * width for width in widths)
    print()
    print(" | ".join(headers[i].ljust(widths[i]) for i in range(len(headers))))
    print(line)
    for row in rows:
        print(" | ".join(row[i].ljust(widths[i]) for i in range(len(headers))))
    print(f"\\nTotal processes displayed: {len(processes)}")


def input_pid():
    """Read and validate a positive integer PID."""
    raw = input("Enter PID: ").strip()
    try:
        pid = int(raw)
        if pid <= 0:
            raise ValueError
        return pid
    except ValueError:
        print("Invalid PID. Please enter a positive integer.")
        return None


def show_process_details():
    pid = input_pid()
    if pid is None:
        return

    details = get_process_details(pid)
    if details is None:
        print(f"Process with PID {pid} does not exist or cannot be accessed.")
        return

    print("\\n========== PROCESS DETAILS ==========")
    labels = [
        ("PID", "pid"),
        ("Name", "name"),
        ("Status", "status"),
        ("Username", "username"),
        ("Parent PID", "ppid"),
        ("Children count", "children_count"),
        ("Number of threads", "num_threads"),
        ("Priority (nice)", "priority"),
        ("Memory (MB)", "memory_mb"),
        ("Created at", "create_time"),
        ("Command", "command"),
    ]
    for label, key in labels:
        value = details.get(key)
        if key == "memory_mb":
            value = _format_value(value)
        print(f"{label:<22}: {value if value is not None else 'N/A'}")


def handle_search():
    keyword = input("Enter process name, command, or PID to search: ").strip()
    results = search_processes(get_processes(), keyword)
    display_processes(results)


def handle_sort():
    print("\\nSort by: 1. Name  2. CPU  3. RAM  4. PID")
    choices = {"1": "name", "2": "cpu", "3": "memory", "4": "pid"}
    choice = input("Choose sort key: ").strip()
    if choice not in choices:
        print("Invalid sort option.")
        return

    direction = input("Order (1. Ascending, 2. Descending): ").strip()
    if direction not in {"1", "2"}:
        print("Invalid order. Please choose 1 or 2.")
        return

    results = sort_processes(
        get_processes(),
        choices[choice],
        reverse=(direction == "2"),
    )
    display_processes(results)


def handle_filter():
    status = input(
        "Enter exact process status (e.g. running, sleeping, stopped, zombie): "
    ).strip()
    results = filter_processes(get_processes(), status)
    display_processes(results)


def _format_duration(seconds):
    if seconds is None:
        return "N/A"
    seconds = int(seconds)
    days, remainder = divmod(seconds, 86400)
    hours, remainder = divmod(remainder, 3600)
    minutes, secs = divmod(remainder, 60)
    return f"{days}d {hours}h {minutes}m {secs}s"


def show_system_info():
    info = get_system_info()
    print("\\n========== SYSTEM INFORMATION ==========")
    rows = [
        ("CPU Used", _format_value(info.get("cpu_used"), "%")),
        ("CPU Idle", _format_value(info.get("cpu_idle"), "%")),
        ("Total RAM", _format_value(info.get("ram_total"), " GB")),
        ("Used RAM", _format_value(info.get("ram_used"), " GB")),
        ("Available RAM", _format_value(info.get("ram_available"), " GB")),
        ("RAM Usage", _format_value(info.get("ram_percent"), "%")),
        ("Uptime", _format_duration(info.get("uptime"))),
        ("Process Count", info.get("process_count")
         if info.get("process_count") is not None else "N/A"),
    ]
    for label, value in rows:
        print(f"{label:<18}: {value}")


def handle_process_control(action):
    pid = input_pid()
    if pid is None:
        return

    # Ask for confirmation before operations that can terminate a process.
    if action in {"terminate", "kill"}:
        confirm = input(
            f"Are you sure you want to {action.upper()} PID {pid}? (y/n): "
        ).strip().lower()
        if confirm not in {"y", "yes"}:
            print("Operation cancelled.")
            return

    action_functions = {
        "suspend": suspend,
        "resume": resume,
        "terminate": terminate,
        "kill": kill,
    }
    success, message = action_functions[action](pid)
    print(message)

def handle_tree():
    raw = input("Enter root PID (press Enter to show all): ").strip()

    if raw == "":
        show_tree(get_processes())
        return

    if not raw.isdigit():
        print("Invalid PID. Please enter a positive integer.")
        return

    try:
        show_tree(get_processes(), int(raw))
    except ValueError as e:
        print(e)

def main():
    while True:
        print(MENU)
        choice = input("Choose an option: ").strip()

        if choice == "1":
            display_processes(get_processes())
        elif choice == "2":
            handle_search()
        elif choice == "3":
            handle_sort()
        elif choice == "4":
            handle_filter()
        elif choice == "5":
            show_process_details()
        elif choice == "6":
            handle_process_control("suspend")
        elif choice == "7":
            handle_process_control("resume")
        elif choice == "8":
            handle_process_control("terminate")
        elif choice == "9":
            handle_process_control("kill")
        elif choice == "10":
            show_system_info()
        elif choice == "11":
            handle_tree()
        elif choice == "0":
            print("Exiting Linux Process Manager. Goodbye!")
            break
        else:
            print("Invalid menu selection. Please choose from 0 to 10.")

        input("\\nPress Enter to return to the menu...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\\nProgram interrupted. Goodbye!")
