import sqlite3
from faker import Faker
import random

fake = Faker()
conn = sqlite3.connect('project/src/project/university.db')
cur = conn.cursor()

#Створення таблиць для груп, викладачів, предметів, студентів та оцінок

cur.execute('''
    CREATE TABLE IF NOT EXISTS groups (
        id INTEGER PRIMARY KEY AUTOINCREMENT, 
        name TEXT NOT NULL
    )
''')

cur.execute('''
    CREATE TABLE IF NOT EXISTS teachers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        full_name TEXT NOT NULL       
    )
''')                 

cur.execute('''
    CREATE TABLE IF NOT EXISTS subjects (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        teacher_id INTEGER,
        FOREIGN KEY (teacher_id) REFERENCES teachers(id)
        
    )
''')

cur.execute('''
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        full_name TEXT NOT NULL,
        group_id INTEGER,
        FOREIGN KEY (group_id) REFERENCES groups(id)
    )
''')

cur.execute('''
    CREATE TABLE IF NOT EXISTS grades (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        subject_id INTEGER,
        grade INTEGER NOT NULL,
        date_received DATE NOT NULL,
        FOREIGN KEY (student_id) REFERENCES students(id),
        FOREIGN KEY (subject_id) REFERENCES subjects(id)
    )
''')

#Заповнення таблиць випадковими даними

groups = ['КН-122', 'КІ-123', 'ІПЗ-121']

for g in groups:
    cur.execute('INSERT INTO groups (name) VALUES (?)', (g,))
    
for _ in range(5):
    cur.execute('INSERT INTO teachers (full_name) VALUES (?)', (fake.name(),))
   
subjects = ['Програмування Python', 'Англійська мова', 'Веб-дизайн', "Комп\n'ютерні мережі", 'Основи захисту інформації'] 
for sub in subjects:
    random_teacher_id = random.randint(1, 5)
    cur.execute('INSERT INTO subjects (name, teacher_id) VALUES (?, ?)', (sub, random_teacher_id))
    
for _ in range(30):
    random_group_id = random.randint(1, 3)
    cur.execute('INSERT INTO students (full_name, group_id) VALUES (?, ?)', (fake.name(), random_group_id))
    
for student_id in range(1, 31):
    for _ in range(20):
        random_subject_id = random.randint(1, 5)
        random_grade = random.randint(60, 100)
        date = fake.date_between(start_date='-1y', end_date='today')
        cur.execute('INSERT INTO grades (student_id, subject_id, grade, date_received) VALUES (?, ?, ?, ?)', (student_id, random_subject_id, random_grade, date))
        
conn.commit()
conn.close()

print("База даних успішно створена та заповнена випадковими даними!")