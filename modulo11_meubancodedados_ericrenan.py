import sqlite3


conn = sqlite3.connect('alls_sall.db')
cursor = conn.cursor()


cursor.execute('''
               
        CREATE TABLE IF NOT EXISTS  tasck (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        tasck_name TEXT NOT NULL
        data_fish NUMBER NOT NULL
        data_star NUMBER NOT NULL
        tarefa-about STRING NOT NULL'''

)