# Linux Process Manager

A terminal-based Linux process manager written in Python with `psutil`.

## Requirements
- Ubuntu / Linux
- Python 3.10+
- Git

## Setup

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv git -y

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run

From the project root:

```bash
python main.py
```

Some processes belong to other users or the operating system. Their information or control actions may require elevated permissions. Run with `sudo` only when necessary and only after understanding which processes you are managing.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
linux-process-manager/
├── main.py
├── requirements.txt
├── README.md
├── core/
│   ├── __init__.py
│   ├── process_info.py
│   ├── system_monitor.py
│   ├── process_search_sort.py
│   └── process_control.py
└── tests/
    ├── __init__.py
    └── test_process_control.py
```

## Shared conventions

- Process-list RAM: MB (RSS).
- System RAM: GB.
- CPU values: percentage.
- Uptime: seconds.
- Priority: Linux nice value.
- Unavailable values: `None`.
- Process-control functions return `(success: bool, message: str)`.
