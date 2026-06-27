# ---------------------------------------
# SQLITE DATABASE
# ---------------------------------------
# DB browser for sqlite: https://sqlitebrowser.org/
# ---------------------------------------

import sqlite3

""" 
# Read and parse JSON data from the file
movies = json.loads(
    Path("resources/movies.json").read_text()
)

# Write data to the database
with sqlite3.connect("resources/db.sqlite3") as conn:
    query = "INSERT INTO Movies VALUES (?, ?, ?)"
    for movie in movies:
        conn.execute(query, tuple(movie.values()))
    conn.commit() 
"""

# Read data from the database
with sqlite3.connect("resources/db.sqlite3") as conn:
    query = "SELECT * FROM Movies"
    cursor = conn.execute(query)
    # movies = cursor.fetchall()
    # print(movies)
    for row in cursor:
        print(row)
