import os
import sqlite3
import numpy as np
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, 'data', 'students.db')
SCHEMA_PATH = os.path.join(BASE_DIR, 'sql', 'schema.sql')
PLOT_PATH = os.path.join(BASE_DIR, 'plots', 'avg_scores.png')

sample_data = [
    ('Анна', 'Математика', 85),
    ('Иван', 'Математика', 78),
    ('Мария', 'Информатика', 92),
    ('Олег', 'Информатика', 88),
    ('Елена', 'Экономика', 95),
    ('Дмитрий', 'Экономика', 81)
]

os.makedirs(os.path.join(BASE_DIR, 'data'), exist_ok=True)
os.makedirs(os.path.join(BASE_DIR, 'plots'), exist_ok=True)

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

with open(SCHEMA_PATH, 'r', encoding='utf-8') as f:
    cursor.executescript(f.read())

cursor.execute('DELETE FROM students')
cursor.executemany(
    'INSERT INTO students (name, subject, score) VALUES (?, ?, ?)',
    sample_data
)
conn.commit()

cursor.execute('SELECT subject, score FROM students')
rows = cursor.fetchall()
conn.close()

subjects = {}
for subject, score in rows:
    subjects.setdefault(subject, []).append(score)

subject_names = list(subjects.keys())
avg_scores = [np.mean(scores) for scores in subjects.values()]

plt.figure(figsize=(8, 5))
plt.bar(subject_names, avg_scores)
plt.title('Средний балл по предметам')
plt.xlabel('Предмет')
plt.ylabel('Средний балл')
plt.tight_layout()
plt.savefig(PLOT_PATH)
