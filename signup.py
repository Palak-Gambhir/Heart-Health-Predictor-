import tkinter as tk
import re
import pymysql 
from tkinter import messagebox, PhotoImage, Entry, Button 

def clear():
    mailEntry.delete(0, tk.END)
    passEntry.delete(0, tk.END)
    nameEntry.delete(0, tk.END)
    cpassEntry.delete(0, tk.END)

def is_valid_email(email):
    # Regular expression pattern for valid email format
    pattern = r'^[a-zA-Z0-9_.]+@[a-zA-Z]+\.(com|net|org)$'
    return re.match(pattern, email)

def login_page():
    signup_window.destroy()
    import signin

def connect_database():
    email = mailEntry.get()
    username = nameEntry.get()
    password = passEntry.get()
    confirm_password = cpassEntry.get()

    if not all((email, username, password, confirm_password)):
        messagebox.showerror("Error", "All fields are required")
    elif not is_valid_email(email):
        messagebox.showerror("Error", "Invalid email format")
    elif len(password) < 6 or len(password) > 20:
        messagebox.showerror("Error", "Password must be between 6 and 16 characters")
    elif len(username) < 5 or len(username) > 20:
        messagebox.showerror("Error", "Username must be between 5 and 20 characters")
    elif password != confirm_password:
        messagebox.showerror("Error", "Password mismatch")
    elif not re.match(r'^[a-zA-Z0-9_.]+$', username):
        messagebox.showerror("Error", "Username can only contain alphabets, numbers, underscore, and dot")
    else:
        try:
            con = pymysql.connect(host='localhost', user='root', password='300503', database='userdata')
            mycursor = con.cursor()
            query = 'CREATE TABLE IF NOT EXISTS data(id INT AUTO_INCREMENT PRIMARY KEY NOT NULL, email VARCHAR(50), username VARCHAR(50), password VARCHAR(20))'
            mycursor.execute(query)
            
            query = 'SELECT * FROM data WHERE username = %s'
            mycursor.execute(query, (username,))
            result = mycursor.fetchone()
            if result:
                messagebox.showerror('Error', 'Username already exists')
                return
            
            query = 'INSERT INTO data(email, username, password) VALUES (%s, %s, %s)'
            mycursor.execute(query, (email, username, password))
            con.commit()
            con.close()
            messagebox.showinfo('Success', 'Registration is successful')
            clear()
            signup_window.destroy()
            import main
        except Exception as e:
            messagebox.showerror("Error", f"Error in database operation: {str(e)}")

signup_window = tk.Tk()
signup_window.geometry("1536x864")
signup_window.title("Signup Page")

background = "#FFEFD5"
signup_window.config(bg=background)

image_icon = PhotoImage(file="Images/icon.png")
signup_window.iconphoto(False, image_icon)

logo = PhotoImage(file="Images/header.png")
myimage = tk.Label(image=logo, bg=background)
myimage.place(x=-2, y=-2)


Detail_entry = tk.Frame(signup_window, width=520, height=530, bg="#FFF5EE")
Detail_entry.place(x=740, y=245)

tk.Label(Detail_entry, text="CREATE AN ACCOUNT", font=("arial 20 bold"), fg="red", bg="#FFF5EE").place(x=125, y=25)
tk.Label(Detail_entry, text="Email", font=("arial 12 bold"), fg="black", bg="#FFF5EE").place(x=50, y=90)
mailEntry = Entry(Detail_entry, width=25, font="arial 15 ", bd=0, bg="#EE0000")
mailEntry.place(x=50, y=120)
tk.Label(Detail_entry, text="Username", font=("arial 12 bold"), fg="black", bg="#FFF5EE").place(x=50, y=160)
nameEntry = Entry(Detail_entry, width=25, font="arial 15 ", bd=0, bg="#EE0000")
nameEntry.place(x=50, y=190)
tk.Label(Detail_entry, text="Password", font=("arial 12 bold"), fg="black", bg="#FFF5EE").place(x=50, y=230)
passEntry = Entry(Detail_entry, width=25, font="arial 15 ", bd=0, bg="#EE0000")
passEntry.place(x=50, y=260)
tk.Label(Detail_entry, text="Confirm Password", font=("arial 12 bold"), fg="black", bg="#FFF5EE").place(x=50, y=300)
cpassEntry = Entry(Detail_entry, width=25, font="arial 15 ", bd=0, bg="#EE0000")
cpassEntry.place(x=50, y=330)

signupbutton = Button(Detail_entry, text="Signup", font=("Arial 16 bold "), fg="white", bg="red", activeforeground="white", activebackground="red", bd=0, cursor="hand2", width=18, command=connect_database)
signupbutton.place(x=50, y=410)

tk.Label(Detail_entry, text="Already have an account?", font=("OpenSans 11 bold"), fg="red", bg="#FFF5EE").place(x=50, y=475)
loginbutton = Button(Detail_entry, text="LOGIN", font=("OpenSans 12 bold underline "), fg="blue", bg="#FFF5EE", activeforeground="blue", activebackground="#FFF5EE", bd=0, cursor="hand2", command=login_page)
loginbutton.place(x=250, y=475)

signup_window.mainloop()
