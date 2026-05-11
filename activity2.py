from tkinter import *
from datetime import date
start= Tk()
start.title("Getting started with widgets")
start.geometry("800x600")
l1=Label(start,text="Hey There!", fg="green", bg="orange")
l1.pack()
full_name= Label(start,text="Full Name", fg="blue", bg="yellow")
full_name.pack()
entry= Entry()
entry.pack()
def greet():
    name=entry.get()
    date_and_time=date.today()
    greeting= f"Hello {name}! Today's date and time is {date_and_time} \n"
    question="I hope you are doing good!"
    txt.insert(END, greeting)
    txt.insert(END, question)
btn= Button(start,text="Click here to Submit",command=greet, fg="white", bg="black")
btn.pack()
txt= Text(height=5)
txt.pack()
start.mainloop()