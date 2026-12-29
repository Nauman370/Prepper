import ttkbootstrap as ttk
import datetime
from tkinter import messagebox
import backend

backend.init_db()

root=ttk.Window(title="Prepper",theme="solar")
root.geometry("800x600")
header=ttk.Frame(root)
header.pack(side="top",fill="x")
style=ttk.Style()
time=backend.total_minutes()
time_hours=time/60
hours_stuidied=ttk.Label(header,text=f"Total time spent studying:{time_hours}")
hours_stuidied.pack(side="")
light_theme=ttk.BooleanVar(value=False)
def theme_switch():
    if light_theme.get() is True:
        style.theme_use("journal")
    else:
        style.theme_use("solar")

theme_button=ttk.Checkbutton(header,text="Light theme",variable=light_theme,command=theme_switch)
theme_button.pack(side="left")


root.mainloop()