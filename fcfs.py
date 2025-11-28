import os  # Import os to handle directories
import threading
import socket
import time
import sys
from datetime import datetime

SERVER_IP = "127.0.0.1"
SERVER_PORT = 12345

pause_flag = threading.Event()
pause_flag.set() # Ensures that the scheduler starts immediately
process_queue = []
queue_lock = threading.Lock()

# Thread lock for logfile
log_lock = threading.Lock()

end_received = False

def scheduler():
    global end_received
    while True:
        pause_flag.wait() 
        with queue_lock:
            if process_queue:
                process = process_queue.pop(0)
                pid, burst_time = process
                # Log that process [pid] started with burst time [burst_time]
                with log_lock:
                    start_log_message = f"Process {pid} started with burst time: {burst_time}s\n"
                    log_file.write(start_log_message)
                    log_file.flush()
                time.sleep(burst_time)
                # Log that process [pid] ran in burst time [burst_time]
                with log_lock:
                    log_message = f"Process {pid} completed in burst time: {burst_time}s\n"
                    log_file.write(log_message)
                    log_file.flush()
                    # End the loop after all processes are handled
            else:
                # End the while loop and the scheduler thread after confirming that the queue is empty and that the END message was received
                if end_received:
                    with log_lock:
                        log_message = f"All processes have been handled\n"
                        log_file.write(log_message)
                        log_file.flush()
                    return


def shell():
    # Runs a loop to check if the shell is running (terminated in "exit" command)
    # Takes input from the shell terminal, if the command matches either "continue", "pause", "list", or "exit", the appropriate processes are executed
   
    global is_running
    is_running=True
    while is_running:
        command = input("Enter your command (pause, continue, list, exit): ").lower().strip()
        if command == "continue":
            pause_flag.set()
            print("Scheduler Continues")
        elif command == "pause":
            pause_flag.clear()
            print("Scheduler Paused")
        elif command == "list":
            with queue_lock:
                if process_queue:
                    print("Processes that are currently in queue: ")
                    for pid, burst_time in process_queue:
                        print(f"PID={pid}, Burst Time={burst_time}s")
                else:
                    print("There are no processes in the queue")
        elif command == "exit":
            print("Exited the FCFS Shell")
            is_running = False
            pause_flag.set()
            break
        else:
            print("Invalid Command")


def main():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client_socket.connect((SERVER_IP, SERVER_PORT))
    except socket.error as e:
        print("Connection failed:", e)
        exit(1)

    print("Connected to the server")

    if not os.path.exists("logs"):
        os.makedirs("logs")

    # Generate log file path inside "logs" folder
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_filename = os.path.join("logs", f"scheduler_log_fcfs_{timestamp}.txt")

    global log_file
    log_file = open(log_filename, "w")

    scheduler_thread = threading.Thread(target=scheduler)
    shell_thread = threading.Thread(target=shell)
    scheduler_thread.start()
    shell_thread.start()

    while True:
        # Receive pid and burst time from simulator and add it to queue as a tuple (pid, burst time)
        data_info = client_socket.recv(1024).decode()

        # End the loop if END message is received
        if data_info == "END":
            global end_received
            end_received = True
            break

        # Split data into list
        process_data = data_info.split()

        # Ensure even number of values (each PID should have a Burst Time)
        if len(process_data) % 2 != 0:
            print(f"Invalid data format: {process_data}")
            continue  # Skip processing if data is incomplete

        # Process multiple PID-burst time pairs -- in case of ValueError caused by socket receiving multiple (PID, burst time) pairs at once
        with queue_lock:
            for i in range(0, len(process_data), 2):
                try:
                    pid = int(process_data[i])
                    burst_time = int(process_data[i + 1])
                except ValueError:
                    print(f"Error converting to integers: {process_data[i:i+2]}")
                    continue  # Skip this iteration if conversion fails

                process_queue.append((pid, burst_time))

                with log_lock:
                    log_message = f"Received process info: PID={pid}, Burst Time={burst_time}s\n"
                    log_file.write(log_message)
                    log_file.flush()

    # Log the completion of the simulator
    with log_lock:
        log_message = f"Simulator has stopped sending processes\n"
        log_file.write(log_message)
        log_file.flush()

    shell_thread.join()
    scheduler_thread.join()
    client_socket.close()
    log_file.close()


if __name__ == "__main__":
    main()