# Min-OSS: CPU Scheduling Project

## Project Overview

The **Min-OSS** project focuses on implementing two fundamental CPU scheduling algorithms: **First-Come-First-Serve (FCFS)** and **Round-Robin (RR)**. This project provides hands-on experience with process scheduling, synchronization, and inter-process communication through sockets. Additionally, a shell interface was developed to control the scheduler in real-time.

---

## File Structure

- **`fcfs.py`**: Python implementation of the First-Come-First-Serve (FCFS) scheduler.
- **`rr.py`**: Python implementation of the Round-Robin (RR) scheduler.
- **`task_generator.py`**: Task simulator that generates and sends tasks to the scheduler.
- **`logs/`**: Directory containing timestamped log files for each run.

---

## Features

1. **Scheduling Algorithms**
   - **FCFS**: Processes are executed in the order they are received.
   - **Round-Robin**: Time-sliced execution based on a defined quantum.

2. **Shell Interface**
   - **pause**: Pauses the scheduler, preventing task execution.
   - **continue**: Resumes the scheduler.
   - **list**: Displays all active processes (waiting or running).

3. **Logging**
   - Logs process receipt, start times, completion events, and shell command usage.
   - Log files are uniquely named using timestamps for easy identification.

4. **Socket Communication**
   - Sockets are used to receive task data from the external simulator.

---

## Contributors

- **Roman Albano**
- **Justin Cordova**
- **Adhavan Swaminathan**

## Running the Project

1. **Start the Task Generator**
   ```bash
   python3 task_generator.py

2. **Run with FCFS**
   ```bash
   python3 fcfs.py

OR

3. **Run with RR**
   ```bash
   python3 rr.py