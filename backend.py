import sqlite3
import os
import sys

if getattr(sys, 'frozen', False):
    base_dir=os.path.dirname(sys.executable)
else:
    base_dir=os.path.dirname(os.path.abspath(__file__))
database_path = os.path.join(base_dir, "study.db")

def init_db():
    with sqlite3.connect(database_path)as database:
        cursor=database.cursor()
        query=("""
                CREATE TABLE IF NOT EXISTS subjects(
                id INTEGER PRIMARY KEY,
                name TEXT UNIQUE,
                hours REAL)
        """)
        cursor.execute(query)

        query1=("""
                 CREATE TABLE IF NOT EXISTS sessions(
                 id INTEGER PRIMARY KEY,
                 subject TEXT,
                 date TEXT,
                 minutes REAL)
        """)

        query2=("""
                CREATE TABLE IF NOT EXISTS goals(
                id INTEGER PRIMARY KEY,
                date TEXT,
                goal TEXT)
        """)

        cursor.execute(query1)
        cursor.execute(query2)

def insertgoal(date,goal):
       with sqlite3.connect(database_path)as database:
              cursor=database.cursor()
              cursor.execute("INSERT INTO goals(date,goal) VALUES(?,?)",(date,goal))

def takegoal():
       with sqlite3.connect(database_path)as database:
              cursor=database.cursor()
              cursor.execute("SELECT*FROM goals ORDER BY id")
              goals=cursor.fetchall()
              return goals
def insert_subjecttable(name,hours):
    with sqlite3.connect(database_path)as database:
            cursor=database.cursor()
            cursor.execute("INSERT INTO subjects(name,hours) VALUES(?,?)",(name,hours))

def updategoal(newgoal,goal_id):
       with sqlite3.connect(database_path)as database:
              cursor=database.cursor()
              cursor.execute("UPDATE goals SET goal =? WHERE id=?",(newgoal,goal_id))
                   


def take_subjects():
     with sqlite3.connect(database_path)as database:
                 cursor=database.cursor()
                 cursor.execute("SELECT*FROM subjects ORDER BY id")
                 rows=cursor.fetchall()
                 return rows

def sessions(subject,date,minutes):
      with sqlite3.connect(database_path)as database:
                       
                cursor=database.cursor()
                cursor.execute("INSERT INTO sessions(subject,date,minutes) VALUES(?,?,?)",
                        (subject,date,minutes))

def take_sessions():
       with sqlite3.connect(database_path)as database:
                              cursor=database.cursor()
                              cursor.execute("SELECT*from sessions ORDER BY id")
                              rows=cursor.fetchall()
                              return rows

def total_minutes():
        with sqlite3.connect(database_path)as database:
            cursor=database.cursor()
            cursor.execute("SELECT SUM(minutes) FROM sessions")
            result=cursor.fetchone()
            if result[0]==None:
                   return 0
            else:
                   return result[0]
        
       
       
      
     

    
