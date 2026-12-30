import datetime
from tkinter import *

def getTime():
    now = datetime.datetime.now()
    return now.strftime("%H:%M:%S")
    
def Clock():
    root = Tk() # Create root window
    root.title("Timer") # Root window title 
    root.geometry("550x400") # Root dimension

    # Adding a label to the root window
    lbl = Label(root, text = getTime())
    lbl.grid()

    def tick(): # Tick check, every 1 seccond
        lbl.config(text=getTime())
        root.after(1000, tick)

    tick()
    root.mainloop() # Execute Tkinter

Clock()