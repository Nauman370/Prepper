import ttkbootstrap as ttk
import time
from tkinter import messagebox
from datetime import datetime
import backend

backend.init_db()

root=ttk.Window(title="Prepper",theme="journal")
root.geometry("800x600")
style=ttk.Style()
prepper_frame=ttk.Frame(root)
prepper_frame.pack(side="left")
prepper_label=ttk.Label(prepper_frame,text="Prepper",font=("Arial",32)) 
prepper_label.pack(side="left")
prepper_label2=ttk.Label(prepper_frame,text="Your study Partner",font=("bold",12))
prepper_label2.pack(side="bottom")
header=ttk.Frame(root)
header.pack(side="top",fill="x")
time=backend.total_minutes()
time_hours=time/60
hours_stuidied=ttk.Label(header,text=f"Total time spent studying:{time_hours:.1f}hours")
hours_stuidied.pack(side="top")
dark_theme=ttk.BooleanVar(value=False)
def theme_switch():
    if dark_theme.get() is True:
        style.theme_use("solar")
    else:
        style.theme_use("journal")

theme_button=ttk.Checkbutton(header,text="dark theme",variable=dark_theme,command=theme_switch,bootstyle="round-toggle")
theme_button.pack(side="bottom")
clock_label=ttk.Label(header)
def clock():
    clock=datetime(1,1,1)
    clock=datetime.strptime(clock,"%H,%M,%S")
    clock.strftime("%H:%M:%S")

    clock_label=ttk.Label(header,text=f"Time:{clock}")
    clock_label.pack(side="right")
    clock_label.after(1,clock)


tabs=ttk.Notebook(root)
tabs.pack(fill="both",expand=True)
tracker=ttk.Frame(tabs)
subjects=ttk.Frame(tabs)
schedule=ttk.Frame(tabs)
Grades=ttk.Frame(tabs)
Progress=ttk.Frame(tabs)

tabs.add(tracker,text="Tracker")
tabs.add(subjects,text="Goals")
tabs.add(schedule,text="Exam time table")
tabs.add(Grades,text="Percentage")
tabs.add(Progress,text="Charts and Summary")
subjectsbox=ttk.Combobox(tracker,width=20,state="readonly")
def refresh_table():
    rows=backend.take_subjects()
    name=[]
    for row in rows:
        name.append(row[1])
    subjectsbox['values']=name
    if name:
        subjectsbox.current(0)
subjectsbox.grid(row=0,column=2)
subject_frame=ttk.Frame(subjects)
subject_frame.pack()
subject_label=ttk.Label(subject_frame,text="Enter your subjects")
subjectentry=ttk.Entry(subject_frame,textvariable=subject_label)
subjectentry.grid(row=0,column=3)


clock()
refresh_table()
root.mainloop()