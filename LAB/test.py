import tkinter as tk

root = tk.Tk()
root.title("Place Example")

# place() allows exact positioning with x, y coordinates
tk.Label(root, text="Name:").place(x=30, y=20)   # Place at (30, 20)
tk.Entry(root).place(x=80, y=20)                 # Place at (80, 20)
tk.Button(root, text="Submit").place(x=80, y=60) # Place at (80, 60)

root.mainloop()
