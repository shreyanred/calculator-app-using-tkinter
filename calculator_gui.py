import tkinter as tk
#imports tkinter module, tk is an alias for easy access

#button click handler
def press(v):
    entry.insert(tk.END, v)
    #called when a number or operator button is clicked
    #Inserts the pressed value at the end of the Entry Weight

def clear():
    entry.delete(0, tk.END)
    #Clears the calculator screen
    #Deletes all characters from index 0 to END

def backspace():
    current = entry.get()
    if current:
        entry.delete(len(current)-1, tk.END)
    '''Delete last character if entry is not empty'''

def Calc():
    try:
        result = eval(entry.get())
        #entry.get() retrives the expression (eg. 5+4)
        #eval() evaluates the string as a python expression

        entry.delete(0, tk.END) #Clears the screen
        entry.insert(0, result) #Displays the result

    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Invalid Expression")
        '''Handles invalid expressions (eg. S++)
        Displays appropriate message instead of crashing'''

#Main window creation
root = tk.Tk() #creates the main application window
root.title("Calculator") #Sets window title
root.configure(bg = "#1e1e1e") #Sets Background color
root.resizable(False, False) #Disables resizing of window

#Entry widget (Display Screen)
entry = tk.Entry(
    root,
    font=("Times new roman", 20),
    bg = "#2d2d2d",
    fg="white",
    bd=0,
    justify="right"
)
'''Text input field
Acts as calculator display
Right-aligned for better calculator look'''

entry.grid(row=0, column=0, columnspan=4, ipadx=12, ipady=10)
'''Places entry at Top
columnspan=4 makes i strech across 4 columns'''

#Button Labels
buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "=", "+"]
'''Represent calculator buttons
Stored in list to reduce repetitive'''

#Dynamic Button Creation
r=1
c=0
'''Rows and Column counters for grid layout'''

for b in buttons:
    cmd = Calc if b == "=" else lambda x=b: press(x)
    '''if button is "=" call calc()
    Otherwise, call press() with the button value
    lambda x=b prevents latebinding issue'''

    tk.Button(
        root,
        text =b,
        command = cmd,
        font = ("Calibri", 14),
        width = 5,
        height = 2,
        bg = "#2600ff" if b in "+-*/" else "#ff00ee",
        fg = "white",
        bd = 0
    ).grid(row=r, column=c, padx=6, pady=6)
    c+=1
    if c==4:
        r+=1
        c=0
    '''Moves to next row after 4 buttons'''

#Clear Button
tk.Button(
    root,
    text="C",
    command=clear,
    font=("Calibri", 14),
    bg = "#ff3b3b",
    fg="white",
    bd=0,
    width=22,
    height=2
).grid(row=r, column=0, columnspan=3, pady=8)

#backspace button
tk.Button(
    root,
    text="X",
    command=backspace,
    font=("Calibri", 14),
    bg = "#fc0000",
    fg="white",
    bd=0,
    width=10,
    height=2
).grid(row=r, column=2, columnspan=2, pady=8)

root.mainloop()
'''Keep the application running'''