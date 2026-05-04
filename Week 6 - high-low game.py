import tkinter as tk
from tkinter import ttk

def click_myButton():
    name = nameText.get()
    resultText.set("Hello "+name)
    
#create root window
root = tk.Tk()
root.title("My GUI")
root.geometry("260x120")

#create a frame and add it to the window
frame = ttk.Frame(root, padding="10 10 10 10")
frame.pack(fill=tk.BOTH, expand=True)

#create label and text field
ttk.Label(frame, text="Your name:").grid(column=0, row=0, sticky=tk.W)
nameText = tk.StringVar() #string value
ttk.Entry(frame, width=25, textvariable=nameText).grid(column=1, row=0)

#create a button and label
myButton=ttk.Button(frame, text="Click me!", command=click_myButton).grid(column=0, row=1, padx=5, pady=5, sticky=tk.W)
ttk.Label(frame, text="Your name:").grid(column=0, row=2, sticky=tk.W)
resultText = tk.StringVar()
ttk.Entry(frame, width=25, textvariable=resultText, state="readonly").grid(column=1, row=2) # notice readonly!

#start the window!
root.mainloop( )
