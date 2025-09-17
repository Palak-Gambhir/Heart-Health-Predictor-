from backend import *
from tkinter import *
import tkinter as tk
from tkinter.ttk import Combobox
from tkinter import messagebox
import numpy as np
import datetime
import os
from datetime import date
import matplotlib
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle,Paragraph
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
matplotlib.use("TkAgg")

background = "#f0ddd5"
framebg = "#62a7ff"
framefg = "#fefbfb"

root = Tk()
root.title(f"Heart Health Predictor")
root.geometry("1536x864")
root.config(bg=background)

# analysis
def analysis():

    name = Name.get()
    D1 = Date.get()
    today = datetime.date.today()
    A = today.year-DOB.get()

    # Check if the name field is empty
    if not name:
        messagebox.showerror("Missing Field", "Please enter the patient's name.")
        return

    if not DOB.get():
        messagebox.showerror("Missing Field", "Please enter the date of birth.")
        return
    
    # Check if age is within a valid range
    if A >100:
        messagebox.showerror("Invalid Age", "Age cannot be more than 100 years.")
        return


    try:
       B = int(selection())
    except:
        messagebox.showerror("missing", "Please select gender!! ")
        return

    try:
        F = int(selection2())
    except:
        messagebox.showerror("missing", "Please select fbs!! ")
        return

    try:
        I = int(selection3())
    except:
        messagebox.showerror("missing", "Please select exang!! ")
        return

    try:
        C = int(selection4())
    except:
        messagebox.showerror("missing", "Please select cpl!! ")
        return

    try:
        G = int(restcg_combobox.get())
    except:
        messagebox.showerror("missing", "Please select restcg!! ")
        return

    try:
        K = int(selection5())
    except:
        messagebox.showerror("missing", "Please select slope!! ")
        return

    try:
        L = int(ca_combobox.get())
    except:
        messagebox.showerror("missing", "Please select ca!! ")
        return

    try:
        M = int(thal_combobox.get())
    except:
        messagebox.showerror("missing", "Please select thal!! ")
        return
    
    try:
        D = int(trestbps.get())
        if D < 90 or D > 200:
            raise ValueError("trestbps value must be between 90 and 200")
    except ValueError:
        messagebox.showerror("Invalid Value", "Please enter a valid trestbps value between 90 and 200")
        return
    
    try:
       E = int(chol.get())
       if E < 100 or E > 300:
            raise ValueError("chol value must be between 100 and 300")
    except ValueError:
        messagebox.showerror("Invalid Value", "Please enter a valid chol value between 100 and 300")
        return

    try:
        H = int(thalach.get())
        if H < 50 or H > 220:
            raise ValueError("thalach value must be between 50 and 220")
    except ValueError:
        messagebox.showerror("Invalid Value", "Please enter a valid thalach value between 50 and 220")
        return

    try:
        J = int(oldpeak.get())
        if J < 0 or J > 6:
            raise ValueError("oldpeak value must be between 0 and 6")
    except ValueError:
        messagebox.showerror("Invalid Value", "Please enter a valid oldpeak value between 0 and 6")
        return


# first graph
    f = Figure(figsize=(5, 5), dpi=100)
    a = f.add_subplot(111)
    a.plot(["Sex", "fbs", "xng"], [B, F, I])
    canvas = FigureCanvasTkAgg(f)
    canvas.get_tk_widget().pack(side=tk.BOTTOM, fill=tk.BOTH, expand=True)
    canvas._tkcanvas.place(width=260, height=250, x=580, y=240)

# second graph
    f2 = Figure(figsize=(5, 5), dpi=100)
    a2 = f2.add_subplot(111)
    a2.plot(["age", "trestbps", "chol", "thalach"], [A, D, E, H])
    canvas2 = FigureCanvasTkAgg(f2)
    canvas2.get_tk_widget().pack(side=tk.BOTTOM, fill=tk.BOTH, expand=True)
    canvas2._tkcanvas.place(width=260, height=250, x=860, y=240)

# THIRD graph
    f3 = Figure(figsize=(5, 5), dpi=100)
    a3 = f3.add_subplot(111)
    a3.plot(["oldpeak", "resticg", "cp"], [J, G, C])
    canvas3 = FigureCanvasTkAgg(f3)
    canvas3.get_tk_widget().pack(side=tk.BOTTOM, fill=tk.BOTH, expand=True)
    canvas3._tkcanvas.place(width=260, height=250, x=580, y=510)

# fourth graph
    f4 = Figure(figsize=(5, 5), dpi=100)
    a4 = f4.add_subplot(111)
    a4.plot(["slope", "ca", "thal"], [K, L, M])
    canvas4 = FigureCanvasTkAgg(f4)
    canvas4.get_tk_widget().pack(side=tk.BOTTOM, fill=tk.BOTH, expand=True)
    canvas4._tkcanvas.place(width=260, height=250, x=860, y=510)


# input data
    input_data = (A, B, C, D, E, F, G, H, I, J, K, L, M)
    input_data_as_numpy_array = np.asanyarray(input_data)

    # reshape the numpy array as we are predicting for only one instance
    imput_data_reshape = input_data_as_numpy_array.reshape(1, -1)

    prediction = model.predict(imput_data_reshape)
    print(prediction[0])
    if (prediction[0] == 0):
        report.config(text=f"Report:{0}", fg="#8dc63f")
        report1.config(text=f"{name}\n you have a healthy heart ")

    else: 
        report.config(text=f"Report:{1}", fg="#ed1c24")
        report1.config(text=f"{name}\n you don't have helathy heart ")

# info window(operated by info button)


def Info():
    icon_window = Toplevel(root)
    icon_window.title("Info")
    icon_window.geometry("900x800+400+100")

    # icon
    icon_image = PhotoImage(file="Images/info.png")
    icon_window.iconphoto(False, icon_image)

    # Heading
    Label(icon_window, text="Information Related To Dataset",
          font="robot 19 bold").pack(padx=20, pady=20)

    # info
    Label(icon_window, text="age - age in years",
          font="arial 11").place(x=20, y=100)
    Label(icon_window, text="sex - sex (1 = male; 0 = female)",
          font="arial 11").place(x=20, y=130)
    Label(icon_window, text="cp - chest pain type (0 = typical angina; 1 = atypical angina; 2 = non-anginal pain; 3 = asymptomatic)",
          font="arial 11").place(x=20, y=160)
    Label(icon_window, text="trestbps - resting blood pressure (in mm Hg on admission to the hospital)",
          font="arial 11").place(x=20, y=190)
    Label(icon_window, text="chol - serum cholestoral in mg/dl",
          font="arial 11").place(x=20, y=220)
    Label(icon_window, text="fbs - fasting blood sugar > 120 mg/dl (1 = true; 0 = false)",
          font="arial 11").place(x=20, y=250)
    Label(icon_window, text="restecg - resting electrocardiographic results (0 = normal; 1 = having ST-T; 2 = hypertrophy)",
          font="arial 11").place(x=20, y=280)
    Label(icon_window, text="thalach - maximum heart rate achieved",
          font="arial 11").place(x=20, y=310)
    Label(icon_window, text="exang - exercise induced angina (1 = yes; 0 = no)",
          font="arial 11").place(x=20, y=340)
    Label(icon_window, text="oldpeak - ST depression induced by exercise relative to rest",
          font="arial 11").place(x=20, y=370)
    Label(icon_window, text="slope - the slope of the peak exercise ST segment (0 = upsloping; 1 = flat; 2 = downsloping)",
          font="arial 11").place(x=20, y=400)
    Label(icon_window, text="ca - number of major vessels (0-3) colored by flourosopy",
          font="arial 11").place(x=20, y=430)
    Label(icon_window, text="thal - 0 = normal; 1 = fixed defect; 2 = reversable defect",
          font="arial 11").place(x=20, y=460)

    icon_window.mainloop()

# info window(operated by info button)


def Tips():
    tip_window = Toplevel(root)
    tip_window.title("Health Tips")
    tip_window.geometry("1536x864")

    # icon
    tip_image = PhotoImage(file="Images/icon.png")
    tip_window.iconphoto(False, tip_image)

    # Heading
    Label(tip_window, text="Tips For Healthy Heart",
          font="robot 19 bold").pack(padx=20, pady=20)

    # health tips
    Label(tip_window, text="1. Regular Exercise: Engage in regular physical activity such as walking, jogging, swimming, or cycling. Aim for at least 150 minutes of moderate-intensity aerobic exercise or 75 minutes of vigorous-intensity exercise per week.", # type: ignore
          font="arial 11").place(x=20, y=100)
    Label(tip_window, text="2. Healthy Diet: Consume a balanced diet rich in fruits, vegetables, whole grains, lean proteins, and healthy fats. Limit intake of saturated and trans fats, cholesterol, sodium, and added sugars.",
          font="arial 11").place(x=20, y=140)
    Label(tip_window, text="3. Maintain a Healthy Weight: Maintain a healthy weight by balancing caloric intake with physical activity. Aim for a Body Mass Index (BMI) within the normal range (18.5-24.9).",
          font="arial 11").place(x=20, y=180)
    Label(tip_window, text="4. Quit Smoking: If you smoke, quit smoking. Smoking is a major risk factor for heart disease and quitting can significantly reduce your risk.",
          font="arial 11").place(x=20, y=220)
    Label(tip_window, text="5. Limit Alcohol: Limit alcohol consumption to moderate levels. Excessive alcohol intake can contribute to high blood pressure, obesity, and heart failure.",
          font="arial 11").place(x=20, y=260)
    Label(tip_window, text="6. Manage Stress: Practice stress-reduction techniques such as deep breathing, meditation, yoga, or spending time in nature. Chronic stress can contribute to high blood pressure and heart disease.",
          font="arial 11").place(x=20, y=300)
    Label(tip_window, text="7. Get Adequate Sleep: Aim for 7-9 hours of quality sleep per night. Poor sleep quality or insufficient sleep can increase the risk of heart disease.",
          font="arial 11").place(x=20, y=340)
    Label(tip_window, text="8. Regular Health Check-ups: Schedule regular check-ups with your healthcare provider to monitor your blood pressure, cholesterol levels, blood sugar levels, and overall heart health.",
          font="arial 11").place(x=20, y=380)
    Label(tip_window, text="9. Stay Hydrated: Drink plenty of water throughout the day to stay hydrated. Dehydration can strain the heart and increase the risk of complications.",
          font="arial 11").place(x=20, y=420)
    Label(tip_window, text="10. Manage Chronic Conditions: If you have chronic conditions such as hypertension, diabetes, or high cholesterol, work with your healthcare provider to manage these conditions effectively.",
          font="arial 11").place(x=17, y=460)
    
    tip_window.mainloop()
# for closing window
def logout():
    confirm = messagebox.askyesno("Logout", "Are you sure you want to logout?")
    if confirm:
        root.destroy()
        import signin  


# clear
def clear():
    Name.get('')
    DOB.get('')
    trestbps.get('')
    chol.get('')
    thalach.get('')
    oldpeak.get('')


# icon 1
image_icon = PhotoImage(file="Images/icon.png")
root.iconphoto(False, image_icon)


    # header section 2
logo = PhotoImage(file="Images/header2.png")
myimage = Label(image=logo, bg=background)
myimage.place(x=0, y=-2)


# frame 3
Heading_entry = Frame(root, width=1500, height=225, bg="#CD5555")
Heading_entry.place(x=318, y=-2)

Label(Heading_entry, text="Registration No.", font="arial 13",
      bg="#CD5555", fg=framefg).place(x=200, y=10)
Label(Heading_entry, text="Date", font="arial 13",
      bg="#CD5555", fg=framefg).place(x=600, y=10)

Label(Heading_entry, text="Patient Nme", font="arial 13",
      bg="#CD5555", fg=framefg).place(x=200, y=100)
Label(Heading_entry, text="Birth Year", font="arial 13",
      bg="#CD5555", fg=framefg).place(x=600, y=100)

def clear_registration(event):
    reg_entry.delete(0, 'end')

with open("registrationno.txt", "r") as file:
    registration_number = file.read().strip()  # Remove leading/trailing whitespaces
    
Registration = IntVar()
Registration.set(registration_number)

reg_entry = Entry(Heading_entry, textvariable=Registration,
                  width=30, font="arial 15", bg="white", fg="black", bd=0,state="disabled")
reg_entry.place(x=200, y=45)

Date = StringVar()
today = date.today()
dl = today.strftime("%d/%m/%Y")
date_entry = Entry(Heading_entry, textvariable=Date, width=30,
                   font="arial 15", bg="white", fg="black", bd=0, state="disabled")
date_entry.place(x=600, y=45)
Date.set(dl)

def validate_name_input(name):
    # Check if the name contains only alphabetic characters or spaces
    if name.isalpha() or " " in name:
        return True
    else:
        messagebox.showerror("Invalid Input", "Please enter a valid name (alphabets  only)")
        return False
    
# Name entry with validation
Name = StringVar()
name_entry = Entry(Heading_entry, textvariable=Name, validate="focusout", validatecommand=(root.register(validate_name_input), '%P'), width=30,
                   font="arial 15", bg="white", fg="black", bd=0)
name_entry.place(x=200, y=130)

def clear_dob(event):
    dob_entry.delete(0, 'end')

DOB = IntVar()
dob_entry = Entry(Heading_entry, textvariable=DOB, width=30,
                  font="arial 15", bg="#ededed", fg="#222222", bd=0)
dob_entry.place(x=600, y=130)
dob_entry.bind('<FocusIn>', clear_dob)


# Body
Detail_entry = Frame(root, width=520, height=520, bg="#CD5555")
Detail_entry.place(x=5, y=240)



# radio button
Label(Detail_entry, text="FILL ALL THE INFORMATION ", font="arial 15 bold",width=30,
      bg="#CD5555", fg="black").place(x=100, y=10)

Label(Detail_entry, text="Sex:", font="arial 15 bold",
      bg="#CD5555", fg="black").place(x=30, y=50)
Label(Detail_entry, text="Fbs:", font="arial 15 bold",
      bg="#CD5555", fg="black").place(x=30, y=90)
Label(Detail_entry, text="Exang:", font="arial 15 bold",
      bg="#CD5555", fg="black").place(x=260, y=50)


def selection():
    if gen.get() == 1:
        Gender = 1
        return Gender
    elif gen.get() == 2:
        Gender = 0
        return Gender


def selection2():
    if fbs.get() == 1:
        Fbs = 1
        return Fbs
    elif fbs.get() == 2:
        Fbs = 0
        return Fbs


def selection3():
    if exang.get() == 1:
        Exang = 1
        return Exang
    elif exang.get() == 2:
        Exang = 0
        return Exang


gen = IntVar()
R1 = Radiobutton(Detail_entry, text="Male", variable=gen,
                 value=1, font="arial 11",bg="#CD5555", command=selection,activebackground="#CD5555")
R2 = Radiobutton(Detail_entry, text="Female", variable=gen,bg="#CD5555",
                 value=2,font="arial 11", command=selection,activebackground="#CD5555")
R1.place(x=100, y=51)
R2.place(x=155, y=51)


fbs = IntVar()
R3 = Radiobutton(Detail_entry, text="True", variable=fbs,bg="#CD5555",
                 value=1,font="arial 11", command=selection2,activebackground="#CD5555")
R4 = Radiobutton(Detail_entry, text="False", variable=fbs,bg="#CD5555",
                 value=2,font="arial 11", command=selection2,activebackground="#CD5555")
R3.place(x=100, y=91)
R4.place(x=155, y=91)

exang = IntVar()
R5 = Radiobutton(Detail_entry, text="Yes", variable=exang,bg="#CD5555",
                 value=1,font="arial 11", command=selection3,activebackground="#CD5555")
R6 = Radiobutton(Detail_entry, text="No", variable=exang,bg="#CD5555",
                 value=2,font="arial 11", command=selection3,activebackground="#CD5555")
R5.place(x=360, y=51)
R6.place(x=410, y=51)


# combobox
Label(Detail_entry, text="Cp:", font="arial 15 bold",bg="#CD5555",
       fg="black").place(x=30, y=150)
Label(Detail_entry, text="Restcg:", font="arial 15 bold",
      bg="#CD5555", fg="black").place(x=30, y=220)
Label(Detail_entry, text="Slope:", font="arial 15 bold",
      bg="#CD5555", fg="black").place(x=30, y=290)
Label(Detail_entry, text="Ca:", font="arial 15 bold",
      bg="#CD5555", fg="black").place(x=30, y=360)
Label(Detail_entry, text="Thal:", font="arial 15 bold",
      bg="#CD5555", fg="black").place(x=30, y=430)


def selection4():
    input = cp_combobox.get()
    if input == "0 = typical angina":
        return 0
    elif input == "1 = atypical angina":
        return 1
    elif input == "2 = non-anginal pain":
        return 2
    elif input == "3 = asymptomatic":
        return 3


def selection5():
    input = slope_combobox.get()
    if input == "0 = upsloping":
        return 0
    elif input == "1 = flat":
        return 1
    elif input == "2 = downsloping":
        return 2


cp_combobox = Combobox(Detail_entry, values=['0 = typical angina', '1 = atypical angina',
                       '2 = non-anginal pain', '3 = asymptomatic'], font="arial 12", state="r", width=15)
restcg_combobox = Combobox(Detail_entry, values=[
                           '0', '1', '2'], font="arial 12", state="r", width=15)
slope_combobox = Combobox(Detail_entry, values=[
                          '0 = upsloping', '1 = flat', '2 = downsloping'], font="arial 12", state="r", width=15)
ca_combobox = Combobox(Detail_entry, values=[
                       '0', '1', '2', '3', '4'], font="arial 12", state="r", width=15)
thal_combobox = Combobox(Detail_entry, values=[
                         '0', '1', '2', '3'], font="arial 12", state="r", width=15)

cp_combobox.place(x=30, y=180)
restcg_combobox.place(x=30, y=250)
slope_combobox.place(x=30, y=320)
ca_combobox.place(x=30, y=390)
thal_combobox.place(x=30, y=460)


# Data Entry box
Label(Detail_entry, text="Smoking:", font="arial 15 bold", bg="#CD5555", fg="black").place(x=260, y=91)
Label(Detail_entry, text="Trestbps:", font="arial 15 bold", bg="#CD5555", fg="black").place(x=260, y=150)
Label(Detail_entry, text="Chol:", font="arial 15 bold", bg="#CD5555", fg="black").place(x=260, y=220)
Label(Detail_entry, text="Thalach:", font="arial 15 bold", bg="#CD5555", fg="black").place(x=260, y=290)
Label(Detail_entry, text="Oldpeak:", font="arial 15 bold", bg="#CD5555", fg="black").place(x=260, y=360)


trestbps = StringVar()
chol = StringVar()
thalach = StringVar()
oldpeak = StringVar()

trestbps_entry = Entry(Detail_entry, textvariable=trestbps,
                       width=15, font="arial 15", bg="white", fg="#222222", bd=0)
chol_entry = Entry(Detail_entry, textvariable=chol, width=15,
                   font="arial 15", bg="white", fg="#222222", bd=0)
thalach_entry = Entry(Detail_entry, textvariable=thalach,
                      width=15, font="arial 15", bg="white", fg="#222222", bd=0)
oldpeak_entry = Entry(Detail_entry, textvariable=oldpeak,
                      width=15, font="arial 15", bg="white", fg="#222222", bd=0)
trestbps_entry.place(x=260, y=180)
chol_entry.place(x=260, y=250)
thalach_entry.place(x=260, y=320)
oldpeak_entry.place(x=260, y=390)


# report
square_report_image = PhotoImage(file="Images/Report.png")
report_background = Label(image=square_report_image, bg=background)
report_background.place(x=1240, y=340)

report = Label(root, font="arial 25 bold", bg="white", fg="#8dc63f")
report.place(x=1280, y=550)

report1 = Label(root, font="arial 10 bold", bg="white")
report1.place(x=1260, y=610)


# button
analysis_button = PhotoImage(file="Images/Analysis.png")
Button(root, image=analysis_button, bd=0, bg=background,
       cursor="hand2", command=analysis).place(x=1250, y=240)


# info button
info_button = PhotoImage(file="Images/info.png")
Button(root, image=info_button, bd=0, bg="#CD5555",
       cursor="hand2", command=Info,activebackground="#CD5555").place(x=495, y=240)


def generate_pdf():
    # Prompt user for confirmation
    confirm = messagebox.askyesno("Confirmation", "Are you sure you want to generate the PDF report?")

    if confirm:
        folder_path = "Records"
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)

        # Get the values from the fields
        registration_no = Registration.get()
        patient_name = Name.get()
        birth_year = DOB.get()
        sex = selection()
        fbs_value = selection2()
        exang_value = selection3()
        cp_value = selection4()
        trestbps_value = trestbps.get()
        chol_value = chol.get()
        thalach_value = thalach.get()
        oldpeak_value = oldpeak.get()
        restcg_value = restcg_combobox.get()
        slope_value = selection5()
        ca_value = ca_combobox.get()
        thal_value = thal_combobox.get()

        # Get current date and time
        current_datetime = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Create a PDF
        file_name = os.path.join(folder_path, f"{patient_name}-{registration_no}.pdf")
        doc = SimpleDocTemplate(file_name, pagesize=letter)
        elements = []

        intro_style = ParagraphStyle(
            name='PredictionStyle',
            fontName='Helvetica-Bold',
            fontSize=20,
            leading=14,
            textColor=colors.black,
            alignment=TA_CENTER,
            spaceAfter=20
        )
        intro_para = Paragraph("REPORT",intro_style)
        elements.append(intro_para)

        data = [
            ["Registration No.", registration_no],
            ["Prediction Date", current_datetime],
            ["Patient Name", patient_name],
            ["Birth Year", birth_year],
            ["Sex", "Male" if sex == 1 else "Female"],
            ["FBS", "True"if fbs_value==1 else "False"],
            ["Exang","Yes" if exang_value==1 else "No"],
            ["CP","Typical Angina" if cp_value==0 else "Atypical Angina" if cp_value==1  else "Non Anginal Pain" if cp_value==2 else "Asymptomatic"],
            ["Restcg",restcg_value],
            ["Slope","Upslopping" if slope_value==0 else "Flat" if slope_value==1  else "Downslopping"],
            ["CA", ca_value],
            ["Thal", thal_value],
            ["Trestbps", trestbps_value],
            ["Chol", chol_value],
            ["Thalach", thalach_value],
            ["Oldpeak", oldpeak_value],
        ]

        # Define the style of the table
        table_style = TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ])

        # Create the table
        table = Table(data)
        table.setStyle(table_style)

        # Add table to the elements list
        elements.append(table)

        # Predict whether the patient has heart disease or not
        input_data = (int(birth_year), sex, int(cp_value), int(trestbps_value), int(chol_value), fbs_value,
                      int(restcg_value), int(thalach_value), exang_value, float(oldpeak_value), int(slope_value), int(ca_value), int(thal_value))
        input_data_as_numpy_array = np.asarray(input_data).reshape(1, -1)
        prediction = model.predict(input_data_as_numpy_array)
        if prediction[0] == 0:
            prediction_result = "Result: You Don't Have A Healthy Heart"
        else:
            prediction_result = "Result: You Have A Healthy Heart"

        # Define paragraph style for prediction result
        prediction_style = ParagraphStyle(
            name='PredictionStyle',
            fontName='Helvetica-Bold',
            fontSize=14,
            leading=14,
            textColor=colors.black,
            alignment=TA_CENTER,  
            spaceBefore=20
        )

        # Add prediction result to the elements list
        prediction_para = Paragraph(prediction_result, prediction_style)
        elements.append(prediction_para)

        # Build the PDF document
        doc.build(elements)
       # Read the current value from the file
        with open("registrationno.txt", "r") as file:
            registration_number_str = file.read().strip()  # Remove leading/trailing whitespaces
            if registration_number_str:
                registration_number = int(registration_number_str)
            else:
                registration_number = 0  # Set a default value if file is empty

        # Increment the value
        registration_number += 1

        # Write the incremented value back to the file
        with open("registrationno.txt", "w") as file:
            file.write(str(registration_number))

        

        # Display a message box after creating the PDF
        messagebox.showinfo("PDF Generated", f"PDF report for {patient_name} has been generated successfully!")

        # Destroy the root window
        root.destroy()
 
        # Import main module
        import main
   
    else:
        messagebox.showinfo("Cancelled", "PDF report generation cancelled.")



# save button
save_button = PhotoImage(file="Images/save.png")
Button(root, image=save_button, bd=0, bg="#CD5555",activebackground="#CD5555",
       cursor="hand2", command=generate_pdf).place(x=1330, y=60)


# smoking and non smoking
button_mode = True
choice = "smoking"


def changemode():
    global button_mode
    global choice

    if button_mode:
        choice = "non-smoking"
        mode.config(image=non_smoking_icon, activebackground="#CD5555")
        button_mode = False
    else:
        choice = "smoking"
        mode.config(image=smoking_icon, activebackground="#CD5555")
        button_mode = True


smoking_icon = PhotoImage(file="Images/smoker.png")
non_smoking_icon = PhotoImage(file="Images/non-smoker.png")
mode = Button(root, image=smoking_icon, bg="#dbe0e3",
              bd=0, cursor="hand2", command=changemode)
mode.place(x=370, y=330)

# LogOut button
logout_icon = PhotoImage(file="Images/logout.png")
logout_button = Button(root, image=logout_icon, bg="#CD5555",activebackground="#CD5555",
                       cursor="hand2", bd=0, command=logout)
logout_button.place(x=1450, y=60)

# tips button
tips_icon = PhotoImage(file="Images/tips.png")
tips_button = Button(root, image=tips_icon, bg="#CD5555",activebackground="#CD5555",
                       cursor="hand2", bd=0,command=Tips)
tips_button.place(x=1330, y=130)


root.mainloop()