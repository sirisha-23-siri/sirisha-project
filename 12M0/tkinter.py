
 import tkinter as tk
 
 #create the main window
 window= tk.TK()
 
 #width andheight
 window.geometry("320*620")
 
 #setting title
 window.title("My first GUI window")
 
 #create a label widget
 label=tk.label(window,text="Hello,world!")
 
 #position the label on the window
 label.pack()
 
 #start the GUI event loop
 window.mainloop()
 
