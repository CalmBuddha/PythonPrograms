import tkinter as tk


print('\n1. ----------------------')


""" root = tk.Tk()
root.title("Pack Example")
root.geometry("800x500")

# pack() automatically places widgets
# one after another (top → bottom by default)
label = tk.Label(root, text="Name:", font=('Poppins', 12))
label.pack()

textbox = tk.Entry(root)
textbox.pack(padx=5, pady=5)

textarea = tk.Text(root, height=10, width=20)
textarea.pack(padx=10, pady=10)

button = tk.Button(root, text="Submit")
button.pack(padx=20, pady=20)

root.mainloop() """


print('\n2. ----------------------')


""" root = tk.Tk()
root.title("Grid Example")
root.geometry("800x500")

# grid() places widgets in rows and columns (like a table)
label = tk.Label(root, text="Name:")
label.grid(row=0, column=0)

textbox = tk.Entry(root) 
textbox.grid(row=0, column=1)  

button = tk.Button(root, text="Submit") 
button.grid(row=1, column=0, columnspan=2) 

root.mainloop() """


print('\n3. ----------------------')


""" root = tk.Tk()
root.title("Place Example")
root.geometry("800x500")

# place() allows exact positioning with x, y coordinates
label = tk.Label(root, text="Name:")
label.place(x=30, y=20)   

textbox = tk.Entry(root)
textbox.place(x=80, y=20)   

button = tk.Button(root, text="Submit")
button.place(x=80, y=60) 

root.mainloop() """


print('\n4. ----------------------')


""" def show_message():
    message = textbox.get()
    print(message)


def show_state():
    print(check_state.get())


root = tk.Tk()
root.title("Show message example")
root.geometry("800x500")

label = tk.Label(root, text="Enter message: ")
label.pack(padx=10, pady=10)

textbox = tk.Entry(root)
textbox.pack(padx=10, pady=10)

button = tk.Button(root, text="Show Message!", command=show_message)
button.pack(padx=10, pady=10)

check_state = tk.IntVar()
checkbutton = tk.Checkbutton(root, text="Tick or Untick", variable=check_state)
checkbutton.pack(padx=10, pady=10)

button2 = tk.Button(root, text="Show checkbutton state!", command=show_state)
button2.pack(padx=10, pady=10)


root.mainloop() """


print('\n5. ----------------------')


""" # Function to show selected option
def show_choice():
    print("You selected:", choice.get())


# Create main window
root = tk.Tk()
root.title("Radio Button Example")
root.geometry("800x500")

# Variable to store selected option
choice = tk.StringVar()
choice.set("Option 1")

# Create radio buttons
rb1 = tk.Radiobutton(root, text="Option 1", variable=choice, value="Option 1")
rb2 = tk.Radiobutton(root, text="Option 2", variable=choice, value="Option 2")
rb3 = tk.Radiobutton(root, text="Option 3", variable=choice, value="Option 3")

# Place them using pack()
rb1.pack()
rb2.pack()
rb3.pack()

# Button to display selected option
btn = tk.Button(root, text="Show Selection", command=show_choice)
btn.pack()

root.mainloop() """


print('\n6. ----------------------')


""" root = tk.Tk()
root.title("Color Option in Tkinter")
root.geometry("800x500")

label = tk.Label(root, text="Name:", font=(
    'Poppins', 12), bg="lightgray", fg="black")
label.pack()

button = tk.Button(root, text="Click Me",
                   activebackground="blue", activeforeground="white")
button.pack(padx=10, pady=10)

textbox = tk.Entry(root, selectbackground="red",
                   selectforeground="blue")
textbox.pack()

root.mainloop() """


print('\n7. ----------------------')


""" def show_selection():
    selected = listbox.get(tk.ACTIVE)
    print('You selected', selected)


root = tk.Tk()
root.title("Listbox Example")
root.geometry("800x500")

listbox = tk.Listbox(root)
listbox.pack()

items = ["Apple", "Banana", "Cherry", "Mango", "Orange"]
for item in items:
    listbox.insert(tk.END, item)  # tk.END adds item at the end

button = tk.Button(root, text="Show Selection", command=show_selection)
button.pack()

root.mainloop() """


print('\n8. ----------------------')


root = tk.Tk()
root.title("Scale Example")
root.geometry("800x500")

scale = tk.Scale(root, from_=0, to=100, orient="horizontal")
scale.pack()

root.mainloop()
