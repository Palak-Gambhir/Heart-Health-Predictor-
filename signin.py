import tkinter as tk
from tkinter import *
from tkinter import messagebox
import pymysql


#Functionality
def login_user():
    if usernameEntry.get() == '' or passwordEntry.get() == '':
        messagebox.showerror("Error", 'All Fields Are Required')
    else:
        try:
            con = pymysql.connect(host='localhost', user='root', password='300503', database='userdata')
            mycursor = con.cursor()
        except Exception as e:
            messagebox.showerror('Error', f'Connection is not established: {str(e)}')
            return

        query = 'use userdata'
        mycursor.execute(query)
        query = 'SELECT * FROM data WHERE username = %s and password= %s'
        mycursor.execute(query, (usernameEntry.get(), passwordEntry.get()))
        row = mycursor.fetchone()
        if row is None:
            messagebox.showerror('Error', 'Invalid username and password')
        else:
            #messagebox.showinfo('Welcome', 'Login successful')
            login_window.destroy()
            import main  # Open the main window

def hide():
    openeye.configure(file="Images/closeye.png")
    passwordEntry.configure(show="*")
    eyebutton.configure(command=show)

def show():
    openeye.configure(file="Images/openeye.png")
    passwordEntry.configure(show="")
    eyebutton.configure(command=hide)

def user_enter(event):
    if usernameEntry.get() == 'username':
        usernameEntry.delete(0, END)

def password_enter(event):
    if passwordEntry.get() == 'password':
        passwordEntry.delete(0, END)

def signup_page():
    login_window.destroy()
    import signup

# GUI
login_window = Tk()
login_window.geometry("1536x864")
login_window.title("Login Page")


background = "#FFEFD5"
login_window.config(bg=background)

image_icon = PhotoImage(file="Images/icon.png")
login_window.iconphoto(False, image_icon)

logo = PhotoImage(file="Images/header.png")
myimage = Label(image=logo, bg=background)
myimage.place(x=-2, y=-2)

Detail_entry =tk.Frame(login_window, width=520, height=470, bg="#FFF5EE")
Detail_entry.place(x=740, y=245)

heading = Label(login_window, text="USER LOGIN", font="arial 25 bold", bg="#FFF5EE", fg="firebrick1")
heading.place(x=870, y=260)

usernameEntry = Entry(login_window, width=18, font="arial 20 ", bd=0,bg="#FFF5EE")
usernameEntry.place(x=800, y=330)
usernameEntry.insert(0, "username")

usernameEntry.bind('<FocusIn>', user_enter)

Frame(login_window, width=271, height=2, bg="black").place(x=800, y=360)

passwordEntry = Entry(login_window, width=18, font="arial 20 ", bd=0,bg="#FFF5EE")
passwordEntry.place(x=800, y=390)
passwordEntry.insert(0, "password")

passwordEntry.bind('<FocusIn>', password_enter)

Frame(login_window, width=271, height=2, bg="black").place(x=800, y=420)

openeye = PhotoImage(file="Images/openeye.png")
eyebutton = Button(login_window, image=openeye, bd=0, bg="#FFF5EE", activebackground="white", cursor="hand2", command=hide)
eyebutton.place(x=1040, y=389)

loginbutton = Button(login_window, text="Login", font=("Arial 16 bold "), fg="white", bg="red", activeforeground="white", activebackground="red", bd=0, cursor="hand2", width=18, command=login_user)
loginbutton.place(x=820, y=480)

signupLabel = Label(login_window, text="Don't have an account?", font=("OpenSans 12 bold"), fg="red", bg="#FFF5EE")
signupLabel.place(x=790, y=570)

newaccountbutton = Button(login_window, text="Create Account", font=("OpenSans 13 bold underline "), fg="blue", bg="#FFF5EE", activeforeground="blue", activebackground="#FFF5EE", bd=0, cursor="hand2", command=signup_page)
newaccountbutton.place(x=1000, y=570)

login_window.mainloop()
