import json
from contextlib import redirect_stdout
from io import StringIO

from process_search_sort import search_processes, sort_processes, filter_processes
from process_tree import show_tree


def load(name):
    with open("sample_data/" + name, encoding="utf-8") as f:
        return json.load(f)


def pids(processes):
    return [p["pid"] for p in processes]


def tree(processes, root_pid=None):
    output = StringIO()
    with redirect_stdout(output):
        show_tree(processes, root_pid)
    return output.getvalue().splitlines()


data = load("sample_processes.json")

# Search: name (any case), command, PID, no result
assert pids(search_processes(data, "firefox")) == [400, 401]
assert pids(search_processes(data, "server.py")) == [301]
assert pids(search_processes(data, "700")) == [700]
assert search_processes(data, "abcxyz") == []

# Sort
assert pids(sort_processes(data, "memory", reverse=True))[0] == 400
assert pids(sort_processes(data, "cpu", reverse=True))[0] == 300
assert sort_processes(data, "name")[0]["name"] == "bash"
assert pids(sort_processes(data, "pid")) == sorted(pids(data))

# Filter: all 5 statuses
assert pids(filter_processes(data, "running")) == [300]
assert pids(filter_processes(data, "STOPPED")) == [500]
assert pids(filter_processes(data, "zombie")) == [600]
assert pids(filter_processes(data, "idle")) == [401, 700]
assert len(filter_processes(data, "sleeping")) == 6

# Tree: every process is printed, one subtree, orphan becomes a root
assert len(tree(data)) == len(data)
assert len(tree(data, 200)) == 4
assert "orphan (800) [sleeping]" in tree(data)

# Real data
real = load("sample_processes_real.json")
assert len(sort_processes(real, "cpu")) == len(real)
assert len(tree(real)) == len(real)

# System information
info = load("sample_system_info.json")
assert 0 <= info["cpu_used"] <= 100
assert info["ram_used"] <= info["ram_total"]
assert info["process_count"] > 0

print("All sample-data checks passed")
