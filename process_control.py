"""Safely perform basic process-control operations on Linux."""

import os
import psutil


def _get_process(pid):
    """Validate PID and return a psutil.Process or raise ValueError."""
    try:
        pid = int(pid)
    except (TypeError, ValueError):
        raise ValueError("Invalid PID. PID must be an integer.")

    # Avoid controlling PID 1 (init/systemd) or this program itself.
    if pid <= 1:
        raise ValueError("PID must be greater than 1.")
    if pid == os.getpid():
        raise ValueError("The Process Manager cannot control itself.")

    return psutil.Process(pid)


def _run_action(pid, action_name):
    """Shared error handling for suspend/resume/terminate/kill."""
    try:
        process = _get_process(pid)

        if action_name == "suspend":
            process.suspend()
            return True, f"Process {process.pid} suspended successfully."

        if action_name == "resume":
            process.resume()
            return True, f"Process {process.pid} resumed successfully."

        if action_name == "terminate":
            process.terminate()  # Sends SIGTERM; the process may handle/ignore it.
            try:
                process.wait(timeout=3)
                return True, f"Process {process.pid} terminated successfully."
            except psutil.TimeoutExpired:
                return False, (
                    f"Termination signal sent to PID {process.pid}, "
                    "but the process did not exit within 3 seconds."
                )

        if action_name == "kill":
            process.kill()  # Sends SIGKILL; cannot be caught or ignored by the target.
            try:
                process.wait(timeout=3)
                return True, f"Process {process.pid} killed successfully."
            except psutil.TimeoutExpired:
                return False, (
                    f"Kill signal sent to PID {process.pid}, "
                    "but exit was not confirmed within 3 seconds."
                )

        return False, "Unsupported process-control action."

    except ValueError as exc:
        return False, str(exc)
    except psutil.ZombieProcess:
        return False, f"PID {pid} is a zombie process and cannot be controlled."
    except psutil.NoSuchProcess:
        return False, f"Process with PID {pid} does not exist."
    except psutil.AccessDenied:
        return False, f"Access Denied: insufficient permission for PID {pid}."
    except psutil.Error as exc:
        return False, f"Process operation failed: {exc}"
    except OSError as exc:
        return False, f"Operating-system error: {exc}"


def suspend(pid):
    """Pause a process (SIGSTOP)."""
    return _run_action(pid, "suspend")


def resume(pid):
    """Continue a stopped process (SIGCONT)."""
    return _run_action(pid, "resume")


def terminate(pid):
    """Request graceful termination (SIGTERM)."""
    return _run_action(pid, "terminate")


def kill(pid):
    """Force termination (SIGKILL)."""
    return _run_action(pid, "kill")
