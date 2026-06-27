
from pathlib import Path

script_dir = Path(__file__).parent      # Path of current script directory
filename = script_dir / 'sample.txt'    # Path of sample.txt file

# The with statement in Python is used to open a file,
# work with it, and automatically close it when the
# block of code is done — even if an error occurs.

# read() - Reads the entire file content as a single string.
# readline() - Reads only one line at a time (including the \n newline).
# readlines() - Reads all lines in file & returns them as a list of strings.

with open('sample.txt', 'w') as f:
    f.write('Hello World!')
    print('Write operation successful.')

with open('sample.txt', 'a') as f:
    f.write("\nGood Morning!")
    print('Write operation successful.')

with open('sample2.txt', 'r') as f:
    text = f.read()
    print(text)

"""
with open(source_file, "r") as src, open(destination_file, "w") as dest:
    contents = src.read()
    dest.write(contents)
"""

