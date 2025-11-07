import os
import sys
import subprocess
import threading
import tkinter as tk
from tkinter import messagebox

# Find the exe/script directory
base_dir = os.path.dirname(sys.executable) if getattr(sys, "frozen", False) else os.path.dirname(__file__)
backend_path = os.path.abspath(os.path.join(base_dir, "..", "back", "main.py"))

def run_backend():
    try:
        subprocess.run(["python", backend_path], check=True)
    except Exception as e:
        messagebox.showerror("Error", str(e))

def start_recognition():
    threading.Thread(target=run_backend, daemon=True).start()

# GUI
root = tk.Tk()
root.title("Optimus Prime - Face Recognition")
root.geometry("400x200")

tk.Label(root, text="Welcome to Optimus Prime!", font=("Arial", 16)).pack(pady=20)
tk.Button(root, text="Start Face Recognition", command=start_recognition).pack(pady=10)
tk.Button(root, text="Exit", command=root.destroy).pack(pady=10)

root.mainloop()
