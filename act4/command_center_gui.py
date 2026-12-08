import tkinter as tk
from tkinter import ttk
import requests

API_URL = "http://127.0.0.1:8000/api/telemetry/"

def fetch_telemetry():
    try:
        response = requests.get(API_URL, timeout=5)
        
        # Check status code before parsing JSON
        if response.status_code == 200:
            data = response.json()
            
            status_val.config(text=data["system_status"], foreground="green")
            nodes_val.config(text=f"{data['active_nodes']} Nodes")
            cpu_val.config(text=f"{data['cpu_load_percent']}%")
            security_val.config(text=data["security_level"])
            updated_val.config(text=data["last_checked"])
            feedback_label.config(text="Connected to Django backend.", foreground="green")
        else:
            feedback_label.config(
                text=f"Server returned error code: {response.status_code}",
                foreground="orange"
            )
            
    except requests.exceptions.ConnectionError:
        status_val.config(text="OFFLINE", foreground="red")
        feedback_label.config(
            text="Server unreachable. Make sure manage.py runserver is active.",
            foreground="red"
        )
    except Exception as err:
        feedback_label.config(text=f"Unexpected error: {err}", foreground="red")

# Main Window Setup
root = tk.Tk()
root.title("Remote Command Center")
root.geometry("420x300")
root.resizable(False, False)

main_frame = ttk.Frame(root, padding=20)
main_frame.pack(fill="both", expand=True)

header = ttk.Label(main_frame, text="REMOTE COMMAND CENTER", font=("Segoe UI", 14, "bold"))
header.grid(row=0, column=0, columnspan=2, pady=(0, 15))

# Telemetry Display Rows
ttk.Label(main_frame, text="System Status:", font=("Segoe UI", 10, "bold")).grid(row=1, column=0, sticky="w", pady=4)
status_val = ttk.Label(main_frame, text="Waiting...", font=("Segoe UI", 10))
status_val.grid(row=1, column=1, sticky="w", padx=15)

ttk.Label(main_frame, text="Active Nodes:", font=("Segoe UI", 10, "bold")).grid(row=2, column=0, sticky="w", pady=4)
nodes_val = ttk.Label(main_frame, text="--", font=("Segoe UI", 10))
nodes_val.grid(row=2, column=1, sticky="w", padx=15)

ttk.Label(main_frame, text="CPU Load:", font=("Segoe UI", 10, "bold")).grid(row=3, column=0, sticky="w", pady=4)
cpu_val = ttk.Label(main_frame, text="--", font=("Segoe UI", 10))
cpu_val.grid(row=3, column=1, sticky="w", padx=15)

ttk.Label(main_frame, text="Security Level:", font=("Segoe UI", 10, "bold")).grid(row=4, column=0, sticky="w", pady=4)
security_val = ttk.Label(main_frame, text="--", font=("Segoe UI", 10))
security_val.grid(row=4, column=1, sticky="w", padx=15)

ttk.Label(main_frame, text="Last Synced:", font=("Segoe UI", 10, "bold")).grid(row=5, column=0, sticky="w", pady=4)
updated_val = ttk.Label(main_frame, text="--", font=("Segoe UI", 10))
updated_val.grid(row=5, column=1, sticky="w", padx=15)

# Refresh Button
refresh_btn = ttk.Button(main_frame, text="Refresh Telemetry", command=fetch_telemetry)
refresh_btn.grid(row=6, column=0, columnspan=2, pady=(18, 8))

# Status Footer
feedback_label = ttk.Label(main_frame, text="Click Refresh to fetch server data.", font=("Segoe UI", 9))
feedback_label.grid(row=7, column=0, columnspan=2)

# Fetch data automatically on startup
fetch_telemetry()

root.mainloop()