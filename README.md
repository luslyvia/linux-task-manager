# Linux Process Manager

A terminal-based Linux process manager written in Python with `psutil`.

## Requirements
- Ubuntu / Linux
- Python 3.10+
- Git

## Setup

Install system dependencies (if not already installed):

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv git -y
```

Clone the repository and set up the virtual environment:

```bash
git clone [https://github.com/luslyvia/linux-task-manager.git](https://github.com/luslyvia/linux-task-manager.git)
cd linux-task-manager
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run

From the project root (with `venv` activated):

```bash
python3 main.py
```

Some processes belong to other users or the operating system. Their information or control actions may require elevated permissions. Run with `sudo` only when necessary and only after understanding which processes you are managing.

```bash
sudo venv/bin/python main.py
```

## Run tests

```bash
python3 -m unittest discover -s tests -v
```

## Project structure

```text
linux-task-manager/
├── sample_data/
│   ├── sample_processes.json
│   ├── sample_processes_real.json
│   └── sample_system_info.json
├── .gitignore
├── README.md
├── main.py
├── process_control.py
├── process_info.py
├── process_search_sort.py
├── process_tree.py
├── requirements.txt
├── system_monitor.py
└── test_with_sample.py
```

## Shared conventions

- Process-list RAM: MB (RSS).
- System RAM: GB.
- CPU values: percentage.
- Uptime: seconds.
- Priority: Linux nice value.
- Unavailable values: `None`.
- Process-control functions return `(success: bool, message: str)`.
