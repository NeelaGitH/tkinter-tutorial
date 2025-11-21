from tkinter import *

root = Tk()

e = Entry(root, width = 50)
e.pack()
e.insert(0, "Enter your name") #default value in insert box

def myClick():
    myLabel = Label(root, text = "Hello " + e.get())
    myLabel.pack()


myButton = Button(root, text = "Enter your name", command= myClick)
myButton.pack()



root.mainloop()