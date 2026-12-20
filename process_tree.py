def show_tree(processes, root_pid=None):
    children = {}
    for process in processes:
        children.setdefault(process["ppid"], []).append(process)

    for kids in children.values():
        kids.sort(key=lambda p: p["pid"])

    if root_pid is None:
        all_pids = {p["pid"] for p in processes}
        roots = [p for p in processes if p["ppid"] not in all_pids]
        roots.sort(key=lambda p: p["pid"])
    else:
        roots = [p for p in processes if p["pid"] == root_pid]
        if not roots:
            raise ValueError("PID not found")

    for root in roots:
        print(f"{root['name']} ({root['pid']}) [{root['status']}]")
        _print_children(root["pid"], children, "")


def _print_children(pid, children, prefix):
    kids = children.get(pid, [])

    for i, kid in enumerate(kids):
        is_last = i == len(kids) - 1
        connector = "└── " if is_last else "├── "
        print(f"{prefix}{connector}{kid['name']} ({kid['pid']}) [{kid['status']}]")

        if is_last:
            new_prefix = prefix + "    "
        else:
            new_prefix = prefix + "│   "

        _print_children(kid["pid"], children, new_prefix)