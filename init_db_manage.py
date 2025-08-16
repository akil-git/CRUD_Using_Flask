import sqlite3

conn = sqlite3.connect("database/database.db")
c = conn.cursor()

# Enable foreign keys
c.execute("PRAGMA foreign_keys = ON;")

# Drop old tables if they exist
c.execute("DROP TABLE IF EXISTS Trainee;")
c.execute("DROP TABLE IF EXISTS Course;")

# Create Course table
c.execute('''
    CREATE TABLE Course(
        CourseId INTEGER PRIMARY KEY AUTOINCREMENT,
        CourseName TEXT NOT NULL,
        CourseDuration TEXT NOT NULL
    )
''')

# Create Trainee table with foreign key
c.execute('''
    CREATE TABLE Trainee(
        TraineeId INTEGER PRIMARY KEY AUTOINCREMENT,
        TraineeName TEXT NOT NULL,
        ContactName TEXT NOT NULL,
        ContactAdress TEXT NOT NULL,
        CourseId INTEGER,
        FOREIGN KEY(CourseId) REFERENCES Course(CourseId) ON DELETE CASCADE
    )
''')

conn.commit()
conn.close()
print("Database created successfully")
