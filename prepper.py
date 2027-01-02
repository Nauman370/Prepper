import ttkbootstrap as ttk
import time
from tkinter import messagebox
from datetime import date
import sqlite3
import backend

backend.init_db()
start_time = 0
stop_time = 0

root = ttk.Window(title="Prepper", theme="journal")
root.geometry("800x600")
style = ttk.Style()

prepper_frame = ttk.Frame(root)
prepper_frame.pack(side="left")
prepper_label = ttk.Label(prepper_frame, text="Prepper", font=("Arial", 32))
prepper_label.pack(side="left")
prepper_label2 = ttk.Label(prepper_frame, text="Your study Partner", font=("bold", 12))
prepper_label2.pack(side="bottom")
header = ttk.Frame(root)
header.pack(side="top", fill="x")
time_backend = backend.total_minutes()
time_hours = time_backend / 60
time_minutes=time_hours*60
hours_stuidied = ttk.Label(header, text=f"Total time spent studying:{time_minutes:.1f} minutes")
def refresh_total():
    global hours_stuidied
    time_backend = backend.total_minutes()
    time_hours = time_backend / 60
    time_minutes=time_hours*60
    hours_stuidied.configure(text=f"Total time spent studying: {time_minutes:.1f} minutes")

hours_stuidied.pack(side="top")
dark_theme = ttk.BooleanVar(value=False)

def theme_switch():
    if dark_theme.get() is True:
        style.theme_use("solar")
    else:
        style.theme_use("journal")

theme_button = ttk.Checkbutton(
    header,
    text="dark theme",
    variable=dark_theme,
    command=theme_switch,
    bootstyle="round-toggle"
)
theme_button.pack(side="bottom")

clock_label = ttk.Label(header, text="", font=("Bold", 42))
clock_label.pack(side="right")

def clock():
    hour = time.strftime("%I")
    minute = time.strftime("%M")
    second = time.strftime("%S")
    week = time.strftime("%A")
    clock_label.configure(text=f"{hour} : {minute} : {second} :{week}")
    clock_label.after(1, clock)


tabs = ttk.Notebook(root)
tabs.pack(fill="both", expand=True)

tracker = ttk.Frame(tabs)
Plan = ttk.Frame(tabs)
schedule = ttk.Frame(tabs)
Grades = ttk.Frame(tabs)
Progress = ttk.Frame(tabs)

tabs.add(tracker, text="Tracker")
tabs.add(Plan, text="Goals")
tabs.add(schedule, text="Exam time table")
tabs.add(Grades, text="Percentage")
tabs.add(Progress, text="Charts and Summary")
tracker.columnconfigure(0, weight=1)
tracker.columnconfigure(1, weight=1)



select_label = ttk.Label(tracker, text="Select Subject:", font=("Arial", 11, "bold"))
select_label.grid(row=0, column=0, padx=20, pady=(20, 5), sticky="w")

subjectsbox = ttk.Combobox(tracker, width=25, state="readonly")
subjectsbox.grid(row=1, column=0, padx=20, pady=(0, 15), sticky="ew")

entersubjectlabel = ttk.Label(tracker, text="Enter the subject you are studying:", font=("Arial", 11, "bold"))
entersubjectlabel.grid(row=2, column=0, padx=20, pady=(10, 5), sticky="w")

subjectsboxentry = ttk.Entry(tracker, width=27)
subjectsboxentry.grid(row=3, column=0, padx=20, pady=(0, 10), sticky="ew")
def add_subject():
    subjectname=subjectsboxentry.get()

    if not subjectname:
        messagebox.showwarning("No subject","Please Enter A Subject")
        return
    backend.insert_subjecttable(subjectname,0)
    subjectsboxentry.delete(0,"end")
    refresh_table()
    
subjectsboxentrybutton = ttk.Button(tracker, text="Save subject", bootstyle="success",command=add_subject)
subjectsboxentrybutton.grid(row=4, column=0, padx=20, pady=(0, 20), sticky="w")

def refresh_table():
    rows = backend.take_subjects()
    name = []
    for row in rows:
        name.append(row[1])
    subjectsbox['values'] = name
    if name:
        subjectsbox.current(0)

var = ttk.IntVar()
var1 = ttk.IntVar()

timer_title = ttk.Label(tracker, text="Study Timer", font=("Arial", 12, "bold"))
timer_title.grid(row=0, column=1, padx=10, pady=(20, 5))

stopwatchvar = ttk.StringVar(value="0")
stopwatch_label = ttk.Label(tracker, textvariable=stopwatchvar, font=("Arial", 36, "bold"), bootstyle="primary")
stopwatch_label.grid(row=1, column=1, rowspan=2, padx=20, pady=10)

def stopwatch():
    global start_time
    if var.get() == 1:
        if start_time == 0:
            start_time = int(time.time())
        elapsed = int(time.time()) - start_time
        stopwatchvar.set(elapsed)
        stopwatch_label.after(1000, stopwatch)

def stopwatch1():
    global start_time, stop_time
    if var.get() == 1:
        var.set(0)
        stop_time = int(time.time())
        elapsed_seconds = stop_time - start_time

        start_time = 0
        stopwatchvar.set("0")

        selected_subject = subjectsbox.get()
        if selected_subject and elapsed_seconds > 0:
            minutes = round(elapsed_seconds / 60, 2)
            today = date.today().isoformat() 

            backend.sessions(selected_subject, today, minutes)

                        
            new_total_hours = backend.total_minutes() / 60
            hours_stuidied.configure(
                text=f"Total time spent studying:{new_total_hours:.1f}hours"
            )

            messagebox.showinfo(
                "Session Saved",
                f"Logged {minutes} minutes for {selected_subject}!",
            )
            messagebox.showinfo("info",f"You studied for {elapsed_seconds}secs or {minutes}minutes")
        elif not selected_subject:
            messagebox.showwarning(
                "No Subject",
                "Select a subject before stopping to log your time.",
            )


btn_frame = ttk.Frame(tracker)
btn_frame.grid(row=3, column=1, padx=20, pady=10)

start_stopwatch = ttk.Checkbutton(
    btn_frame,
    text="Start",
    variable=var,
    onvalue=1,
    offvalue=0,
    command=stopwatch,
    bootstyle="success-toolbutton",
    width=10
)
start_stopwatch.grid(row=0, column=0, padx=5)

stop_watch = ttk.Button(
    btn_frame,
    text="Stop",
    command=stopwatch1,
    bootstyle="danger",
    width=10
)
stop_watch.grid(row=1, column=0, padx=0)

update_totaltime_btn=ttk.Button(prepper_frame,text="Update total time",command=refresh_total)
update_totaltime_btn.pack(side="right")
history_frame=ttk.Frame(tracker)
history_frame.grid(row=6,column=2,padx=20,pady=5)
history_columns = ("Subjects", "Hours", "Date")
history_tree=ttk.Treeview(tracker,bootstyle="info",columns=history_columns,show="headings")
history_tree.column("Subjects",width=120)
history_tree.column("Hours",width=120)
history_tree.column("Date",width=120)

history_tree.heading("Subjects",text="Subject")
history_tree.heading("Hours",text="Time Studied")
history_tree.heading("Date",text="Date")
history_tree.grid(row=1,column=2,rowspan=5)
def loadhistory():
    history_tree.delete(*history_tree.get_children())
    data=backend.take_sessions()
    for row in data:
        history_tree.insert("","end",iid=row[0],values=(row[1],row[3],row[2]))
    
def deletehistory():
    selected=history_tree.selection()
    if not selected:
        messagebox.showerror("Error","Select a session")
        return
    index=selected[0]
    with sqlite3.connect("study.db")as database:
        cursor=database.cursor()
        cursor.execute("DELETE FROM sessions WHERE id=?",(index,))
    loadhistory()
def deleteall():
    question=messagebox.askyesno("Sure?","Do you want to delete all sessions?")
    if question:
        with sqlite3.connect("study.db")as database:
            cursor=database.cursor()
            cursor.execute("DELETE FROM sessions")
        loadhistory()

load_button=ttk.Button(tracker,text="Load History",command=loadhistory)
load_button.grid(row=7,column=2,padx=20,pady=5)

delete_button=ttk.Button(tracker,text="Delete",command=deletehistory)
delete_button.grid(row=7,column=3,padx=10,pady=5)

delete_all_button=ttk.Button(tracker,text="Delete all sessions",command=deleteall)
delete_all_button.grid(row=9,column=3,pady=10)
todo_frame = ttk.Frame(Plan)
todo_frame.grid(padx=20, pady=20)
label1 = ttk.Label(todo_frame, text="Enter your Plan")
label1.grid(row=0, column=0)
todo_entry=ttk.Entry(todo_frame)
todo_entry.grid(row=3,column=1)
todo_columns=("Date","Goal")
todo_tree=ttk.Treeview(todo_frame,bootstyle="info",columns=todo_columns,show="headings")
todo_tree.heading("Date",text="Date")
todo_tree.heading("Goal",text="Task")
todo_tree.grid(row=5,column=5)

def addgoal():
    goal=todo_entry.get()
    date_goal=date.today().isoformat()
    if not goal:
        messagebox.showerror("Error","Enter a Goal")
        return
    backend.insertgoal(date_goal,goal)
    todo_entry.delete(0,"end")
def loadgoal():
    todo_tree.delete(*todo_tree.get_children())
    data=backend.takegoal()
    for row in data:
        todo_tree.insert("","end",iid=row[0],values=(row[1],row[2]))

def deletegoal():
    selected=todo_tree.selection()
    if not selected:
        messagebox.showerror("Error","Select a row to delete")
    index=selected[0]
    with sqlite3.connect("study.db")as database:
        cursor=database.cursor()
        cursor.execute("DELETE FROM goals WHERE id=?",(index))
    loadgoal()

def updategoal():
    selected=todo_tree.selection()
    if not selected:
        messagebox.showerror("Error","Select the goal to be updated")
    for id in selected:
        row=todo_tree.item(id,"values")
        stringtextgoal=str(row[1])

        if not stringtextgoal.startswith("✔ "):
            new_goal=f"✔{stringtextgoal}"
            backend.updategoal(new_goal,id)
            loadgoal()

todo_btn=ttk.Button(todo_frame,text="Enter Goal",command=addgoal)
todo_btn.grid(row=8,column=4)

todo_loadbtn=ttk.Button(todo_frame,text="Load Goals",command=loadgoal)
todo_loadbtn.grid(row=8,column=5)

complete_btn=ttk.Button(todo_frame,text="Mark as complete",command=updategoal)
complete_btn.grid(row=3,column=5)

todo_btndelete=ttk.Button(todo_frame,text="Delete goal",command=deletegoal)
todo_btndelete.grid(row=8,column=6)


clock()
refresh_table()
root.mainloop()
