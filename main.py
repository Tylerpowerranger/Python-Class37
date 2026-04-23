#Using the place commmand for positioning the widgets
from tkinter import *
root=Tk()
root.title('Login App')
root.geometry('400x400')

#Create a frame
frame1=Frame(master=root,height=200,width=360,bg="#00EDED")

label1=Label(frame1,text="Full Name",bg="#00FF72",fg="#000000",width=12)
label2=Label(frame1,text="Email ID",bg="#00FF72",fg="#000000",width=12)
label3=Label(frame1,text="Password",bg="#00FF72",fg="#000000",width=12)

text_box1=Entry(frame1)
text_box2=Entry(frame1)
text_box3=Entry(frame1,show="*")

# Function to display message

def display():

    name = text_box1.get()

    greet = "Hey "+name

    message = "\nCongratulations for your new account!"

    text_area1.insert(END, greet)

    text_area1.insert(END, message)

text_area1=Text(bg="#E31010",fg="#E8C8C8")
button1=Button(text="Create account",command=display,bg="#FF7E00")

# Arrange all widgets

frame1.place(x=20,y=0)

label1.place(x=20, y=20)

text_box1.place(x=150, y=20)

label2.place(x=20, y=80)

text_box2.place(x=150, y=80)

label3.place(x=20, y=140)

text_box3.place(x=150, y=140)

button1.place(x=130, y=210)

text_area1.place(y=250)

# Start the GUI event loop

root.mainloop()