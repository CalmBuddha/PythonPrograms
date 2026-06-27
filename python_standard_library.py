# ----------------------------
# PYTHON STANDARD LIBRARY
# ----------------------------

from pathlib import Path
from time import ctime
import shutil
from zipfile import ZipFile
import csv
import json
import sqlite3
import time
from datetime import datetime, timedelta
import random
import string
import subprocess
from pprint import pprint


print('\n1. ----------------------')


# ----------------------------
# PATH
# ----------------------------
# Refer: https://docs.python.org/3/library/pathlib.html
# ----------------------------

# For mac & linux systems
# Path("/usrlocal/bin")

# For window systems
# Path("C:\\Users\\Ale\\Downloads")
# Path(r"C:\Users\Ale\Downloads")

# Current path
print(Path())  # .

# Relative path
p = Path("my_packages/__init__.py")
print(p)  # my_packages\__init__.py

# Combine path
# p = Path() / Path("sample.txt")
p = Path() / "sample.txt"
print(p)  # sample.txt

# Home directory of current user
print(Path.home())  # C:\Users\Ale


print('\n2. ----------------------')


path = Path("my_package/__init__.py")
print(path.exists())    # True
print(path.is_file())   # True
print(path.is_dir())    # False
print(path.name)        # __init__.py
print(path.stem)        # __init__
print(path.suffix)      # .py
print(path.parent)      # my_package

# Keep the same path but change the file name
path = path.with_name("sales.py")
print(path)  # my_package\sales.py

# Keep the same path but change the file extension
path = path.with_suffix(".txt")
print(path)  # my_package\sales.txt


print('\n3. ----------------------')


# path = Path("newfolder")
# path.mkdir()
# path.rename("new_folder")
# path.rmdir()

path = Path("my_package")
for p in path.iterdir():
    print(p)

print()

# Retrieve only directories from the given path
path = Path("my_package")
paths = [p for p in path.iterdir() if p.is_dir()]
pprint(paths, width=1)

print()

# Retrieve only directories using glob
path = Path("my_package")
directories = [p for p in path.glob("*") if p.is_dir()]
pprint(directories, width=1)

print()

# Retrieve directories recursively using rglob
path = Path("my_package")
directories = [p for p in path.rglob("*") if p.is_dir()]
pprint(directories, width=1)

print()

# Retrieve .py files recursively using rglob
path = Path("my_package")
py_files = [p for p in path.rglob("*.py")]
pprint(py_files, width=1)


print('\n4. ----------------------')


path = Path("my_package/__init__.py")
# path.rename("init.txt")
# path.unlink()
# path.read_bytes()
# path.write_bytes()
# path.read_text()
# path.write_text("....")
# print(path.stat())

# Display the file creation time in a human-readable format
creation_time = ctime(path.stat().st_birthtime)
print(creation_time)


print('\n5. ----------------------')


# Copy the contents of one file to another file
src = Path("sample.txt")
dst = Path("sample2.txt")

# Option 1: Copy using pathlib
# dst.write_text(src.read_text())

# Option 2: Copy using shutil
shutil.copy(src, dst)


print('\n6. ----------------------')


# ----------------------------
# ZIP FILE
# ----------------------------

# from zipfile import ZipFile
# from pathlib import Path

# Zip all files include subfolders
with ZipFile("my_package.zip", "w") as zip:
    for p in Path("my_package").rglob("*"):
        zip.write(p)

with ZipFile("my_package.zip", "r") as zip:
    pprint(zip.namelist(), width=1)

    print()

    info = zip.getinfo("my_package/sales.py")
    print(info.file_size)
    print(info.compress_size)

    print()

    zip.extractall("extracted")
    print("Zip extracted successfully")


print('\n7. ----------------------')


# ----------------------------
# CSV FILE
# ----------------------------

# import csv

with open("resources/data.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["transaction_id", "product_id", "price"])
    writer.writerow(["1000", "1", "5"])
    writer.writerow(["1001", "2", "17"])

with open("resources/data.csv", "r", newline="") as file:
    csv_reader = csv.reader(file)
    # print(list(csv_reader))
    for row in csv_reader:
        print(row)


print('\n8. ----------------------')


# ---------------------------------------
# JSON FILE (JAVASCRIPT OBJECT NOTATION)
# ---------------------------------------

# import json
# from pathlib import Path

movies = [
    {'id': 1, 'title': 'Terminator', 'year': 1989},
    {'id': 2, 'title': 'Kindergarden Cop', 'year': 1993}
]

# Write data to a JSON file
data = json.dumps(movies, indent=4)
Path("resources/movies.json").write_text(data)

# Read data from the JSON file
data = Path("resources/movies.json").read_text()
movies = json.loads(data)
print(movies)
print(movies[0]["title"])


print('\n9. ----------------------')


# ---------------------------------------
# SQLITE DATABASE
# ---------------------------------------

# import sqlite3
# from pathlib import Path
# import json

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


print('\n10. ----------------------')


# ---------------------------------------
# TIMESTAMP
# ---------------------------------------

# import time

# Print the current Unix timestamp (seconds since January 1, 1970)
print(time.time())  # 1765826082.1582692


def send_emails():
    pass


start_time = time.time()
send_emails()
end_time = time.time()
duration = end_time - start_time
print(duration)


print('\n11. ----------------------')


# ---------------------------------------
# DATETIME
# ---------------------------------------
# Refer: https://docs.python.org/3/library/datetime.html
# ---------------------------------------

# from datetime import datetime
# import time

dt1 = datetime(2018, 1, 1)  # 2025-01-01 00:00:00
dt2 = datetime.now()        # 2025-12-16 00:59:22.575145
dt3 = datetime.strptime("2025/1/1", "%Y/%m/%d")  # 2025-01-01 00:00:00
dt4 = datetime.fromtimestamp(time.time())  # 2025-12-16 01:00:57.117171

print(f"{dt2.year}/{dt2.month}")  # 2025/12
print(dt2.strftime("%Y/%m"))      # 2025/12

print(dt2 > dt1)  # True


print('\n12. ----------------------')


# ---------------------------------------
# TIMEDELTA
# ---------------------------------------

# from datetime import datetime, timedelta

dt1 = datetime(2018, 1, 1) + timedelta(days=1, seconds=1000)
dt2 = datetime.now()

duration = dt2 - dt1
print(duration)
print("Days ", duration.days)
print("Seconds ", duration.seconds)
print("Total_seconds ", duration.total_seconds())


print('\n13. ----------------------')


# ---------------------------------------
# RANDOM VALUES
# ---------------------------------------

# import random
# import string

print(random.random())
print(random.randint(1, 10))
print(random.choice([1, 2, 3]))
print(random.choices([1, 2, 3, 4, 5], k=2))

# Password generator
special_char = "!@#$%^&*()-_=+[]{}<>?/|"
characters = string.ascii_letters + string.digits + special_char
random_code = ''.join(random.choices(characters, k=16))
print(random_code)

# Shuffle list
nums = [1, 2, 3, 4, 5]
random.shuffle(nums)
print(nums)


print('\n14. ----------------------')


# ---------------------------------------
# OPENING WEB BROWSER
# ---------------------------------------

# import webbrowser

""" 
print("Deployment completed")
webbrowser.open("https://www.google.com") 
"""


print('\n15. ----------------------')


# ---------------------------------------
# SUB-PROCESS
# ---------------------------------------

# import subprocess

try:
    completed = subprocess.run(['python', 'other.py'],
                               capture_output=True,
                               text=True,
                               check=True)

    print('args', completed.args)
    print('returncode', completed.returncode)
    print('stderr', completed.stderr)
    print('stdout', completed.stdout)
except subprocess.CalledProcessError as ex:
    print(ex)
