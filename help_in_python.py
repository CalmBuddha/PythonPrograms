# ========================================================
# Help in Python
# Refer: https://drive.google.com/file/d/1rGHe6iRcSXJvTAYelgKWq-XecpQYmoaO/view?usp=sharing
# ========================================================

import pydoc
from pprint import pprint
import numpy as np

help(list)
# help(np.sort)

# ========================================================

# Shows all available methods of an object.
# pprint(dir(str))

# ========================================================

# Check an object's type.
""" x = [1, 2, 3]
print(type(x))  # <class 'list'> """

# ========================================================
# Export to text file.
# import pydoc
""" with open("output.txt", "w") as file:
    file.write(pydoc.render_doc(np.sort)) """

# ========================================================
