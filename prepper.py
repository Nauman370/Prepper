import ttkbootstrap as ttk
import time
from tkinter import messagebox
import backend

backend.init_db()
start_time=0
stop_time=0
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
time_backend=backend.total_minutes()
time_hours=time_backend/60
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
clock_label=ttk.Label(header,text="",font=("Bold",42))
clock_label.pack(side="right")
def clock():
    hour=time.strftime("%I")
    minute=time.strftime("%M")
    second=time.strftime("%S")
    week=time.strftime("%A")
    clock_label.configure(text=f"{hour} :  {minute} :  {second} :{week}")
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
subjectsbox.pack(side="top")
subject_frame=ttk.Frame(subjects)
subject_frame.pack()
subject_label=ttk.Label(subject_frame,text="Enter your subjects")
subjectentry=ttk.Entry(subject_frame,textvariable=subject_label)
subjectentry.pack(side="top") 

var=ttk.IntVar()
var1=ttk.IntVar()
stopwatchvar=ttk.StringVar(value="0")
stopwatch_label=ttk.Label(tracker,textvariable=stopwatchvar,font=("Bold",25))
stopwatch_label.pack(side="top",pady=60)
def stopwatch():
    global start_time
    if var.get() == 1:
        if start_time==0:

            start_time = int(time.time())
        elapsed = int(time.time()) - start_time
        stopwatchvar.set(elapsed)
        stopwatch_label.after(1000,stopwatch)
def stopwatch1():
    global stop_time
    if var.get() == 1:
        var.set(0)
        stop_time = int(time.time())
        elapsed = stop_time - start_time
        stopwatchvar.set(elapsed)

start_stopwatch = ttk.Checkbutton(tracker, text="Start", variable=var, onvalue=1, offvalue=0, command=stopwatch)
start_stopwatch.pack(pady=10, side="top")
stop_watch = ttk.Button(tracker, text="Stop", command=stopwatch1)
stop_watch.pack(padx=10, pady=10, side="top")
clock()
refresh_table()
root.mainloop()