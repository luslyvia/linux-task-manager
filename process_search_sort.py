ALLOWED_SORT_KEYS = ["pid", "name", "cpu", "memory", "priority"]

ALLOWED_STATUS = [
    "running", "sleeping", "stopped", "zombie", "idle"
]


def search_processes(processes, keyword):
    keyword = keyword.lower().strip()

    if keyword == "":
        raise ValueError("Keyword must not be empty")

    results = []

    for process in processes:
        pid = str(process["pid"])
        name = process["name"].lower()
        command = process["command"].lower()

        if keyword in pid or keyword in name or keyword in command:
            results.append(process)

    return results


def sort_processes(processes, key, reverse=False):
    if key not in ALLOWED_SORT_KEYS:
        raise ValueError(f"Invalid sort key. Choose from: {ALLOWED_SORT_KEYS}")

    if key == "name":
        return sorted(processes, key=lambda p: p["name"].lower(), reverse=reverse)

    return sorted(processes, key=lambda p: p[key], reverse=reverse)


def filter_processes(processes, status):
    status = status.lower().strip()

    if status not in ALLOWED_STATUS:
        raise ValueError(f"Invalid status. Choose from: {ALLOWED_STATUS}")

    results = []

    for process in processes:
        if str(process.get("status")).lower() == status:
            results.append(process)

    return results
