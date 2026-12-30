# Tkinter interface

from tkinter import *

root = Tk() # Create root window
root.title("Timer") # Root window title 
root.geometry("550x400") # Root dimension

# Adding a label to the root window
value = "testing"
lbl = Label(root, text = value)
lbl.grid()

root.mainloop() # Execute Tkinter

