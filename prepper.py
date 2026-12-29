import ttkbootstrap as ttk
import datetime
from tkinter import messagebox
import backend

backend.init_db()

root=ttk.Window(title="Prepper",theme="dracula-dark")
root.geometry("800x600")
header=ttk.Frame(root)
time=backend.total_minutes.get()
time_hours=time/60
hours_stuidied=ttk.Label(header,text=f"Total time spent studying:{time_hours}")
hours_stuidied.pack(side="left")