import random
import string

special_char = "!@#$%^&*()-_=+[]{}<>?/|"
characters = string.ascii_letters + string.digits + special_char
random_password = ''.join(random.choices(characters, k=20))
print(random_password)