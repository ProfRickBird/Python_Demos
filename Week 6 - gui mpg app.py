import tkinter as tk 
from tkinter import ttk 

def click_calculate_button():
    miles = float( miles_text.get() )
    gallons = float( gallons_text.get() )
    if gallons == 0.0:
        mpg_text.set('Error. Zero gallons.')
    else:
        mpg = miles / gallons
        mpg_text.set( f'{mpg:.1f}' )
        
def click_save_button():
    pass

# create root window
root = tk.Tk()
root.title('MPG Calculator')
root.geometry('360x260')

# create frame and add it to the root window
frame = ttk.Frame(root, padding='20 20 20 20')
frame.pack(fill=tk.BOTH, expand=True)

# create input labels and text fields
ttk.Label(frame, text='Miles Driven: ', padding='20 20 20 20').grid(column=0, row=0, sticky=tk.W)
miles_text = tk.StringVar()   # string variable
ttk.Entry(frame, width=30, textvariable=miles_text).grid(column=1, row=0)
ttk.Label(frame, text='Gallons Used: ', padding='20 20 20 20').grid(column=0, row=1, sticky=tk.W)
gallons_text = tk.StringVar()   # string variable
ttk.Entry(frame, width=30, textvariable=gallons_text).grid(column=1, row=1)

# create our button
calculate_button = ttk.Button(frame, text='Calculate', command=click_calculate_button).grid(column=0, row=2)
save_button = ttk.Button(frame, text='Save', command=click_save_button).grid(column=1, row=2, sticky=tk.W)

# create output label and text field
ttk.Label(frame, text='MPG: ', padding='20 20 20 20').grid(column=0, row=3, sticky=tk.W)
mpg_text = tk.StringVar()   # string variable
ttk.Entry(frame, width=30, textvariable=mpg_text, state='readonly').grid(column=1, row=3)

# start the window!
root.mainloop()