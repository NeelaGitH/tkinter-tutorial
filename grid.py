from tkinter import *

root = Tk()

#Creating a Label Widget
myLabel1 = Label(root, text = "Hello World!")
myLabel2 = Label(root, text = "My name is Neela")
myLabel3 = Label(root, text = "My name is Pritam")


#Shoving it onto the screen
myLabel1.grid(row = 0, column = 5)
myLabel2.grid(row = 0, column = 10)
myLabel3.grid(row = 0, column = 15)


root.mainloop()