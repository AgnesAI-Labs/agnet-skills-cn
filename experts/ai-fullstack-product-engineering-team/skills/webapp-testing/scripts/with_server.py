#!/usr/bin/env python3
"""Start project servers, run a test command, and stop the server processes."""

import argparse
import os
import shlex
import signal
import socket
import subprocess
import sys
import time
from pathlib import Path


def is_server_ready(port, process, timeout=30):
    """Wait for a local TCP listener, failing early if the server exits."""
    start = time.time()
    while time.time() - start < timeout:
        if process.poll() is not None:
            return False
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=1):
                return True
        except OSError:
            time.sleep(0.5)
    return False


def stop_server(process):
    """Stop the started process tree where the platform supports it."""
    if process.poll() is not None:
        return
    try:
        if os.name == "nt":
            subprocess.run(
                ["taskkill", "/PID", str(process.pid), "/T", "/F"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                check=False,
            )
        else:
            os.killpg(process.pid, signal.SIGTERM)
        process.wait(timeout=5)
    except subprocess.TimeoutExpired:
        if os.name == "nt":
            subprocess.run(
                ["taskkill", "/PID", str(process.pid), "/T", "/F"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                check=False,
            )
        else:
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
        process.wait()
    except ProcessLookupError:
        pass


def main():
    parser = argparse.ArgumentParser(
        description="Start trusted project server commands, run a test command, and stop servers."
    )
    parser.add_argument(
        "--server", action="append", dest="servers", required=True,
        help="Server command as a quoted argument string, for example 'npm run dev'. Shell operators are not supported.",
    )
    parser.add_argument(
        "--port", action="append", dest="ports", type=int, required=True,
        help="Local port for each server, in the same order as --server.",
    )
    parser.add_argument(
        "--server-cwd", action="append", dest="server_cwds",
        help="Working directory for each server, in the same order as --server. Defaults to the current directory.",
    )
    parser.add_argument("--timeout", type=int, default=30, help="Readiness timeout in seconds per server.")
    parser.add_argument("command", nargs=argparse.REMAINDER, help="Test command to run after the servers are ready.")
    args = parser.parse_args()

    if args.command and args.command[0] == "--":
        args.command = args.command[1:]
    if not args.command:
        parser.error("a test command is required after --")
    if len(args.servers) != len(args.ports):
        parser.error("the number of --server and --port values must match")
    if args.server_cwds and len(args.server_cwds) != len(args.servers):
        parser.error("provide one --server-cwd for each --server, or omit them all")

    base = Path.cwd().resolve()
    server_specs = []
    for index, (command, port) in enumerate(zip(args.servers, args.ports)):
        argv = shlex.split(command)
        if not argv:
            parser.error("server commands cannot be empty")
        cwd_text = args.server_cwds[index] if args.server_cwds else "."
        cwd = (base / cwd_text).resolve()
        if not cwd.is_dir():
            parser.error(f"server working directory does not exist: {cwd_text}")
        server_specs.append((argv, port, cwd))

    processes = []
    try:
        for index, (argv, port, cwd) in enumerate(server_specs, start=1):
            print(f"Starting server {index}/{len(server_specs)} in {cwd}: {argv[0]}")
            kwargs = {"cwd": str(cwd)}
            if os.name == "nt":
                kwargs["creationflags"] = subprocess.CREATE_NEW_PROCESS_GROUP
            else:
                kwargs["start_new_session"] = True
            process = subprocess.Popen(argv, **kwargs)
            processes.append(process)
            if not is_server_ready(port, process, timeout=args.timeout):
                raise RuntimeError(f"Server did not become ready on port {port} within {args.timeout}s")
            print(f"Server ready on port {port}")

        result = subprocess.run(args.command, cwd=str(base), check=False)
        return result.returncode
    finally:
        for process in reversed(processes):
            stop_server(process)


if __name__ == "__main__":
    sys.exit(main())
