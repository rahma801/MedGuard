
import tkinter as tk
from auth.login import login
from auth.permissions import change_role
from dashboard.doctor import create_doctor_dashboard
from dashboard.admin import create_admin_dashboard
from database.patient import get_patients_for_doctor
 

# Create the main window
root = tk.Tk()

# Window settings
root.title("MedGuard")
root.geometry("750x600")
root.configure(bg="#101F33")
root.resizable(False, False)

# craete loging page and put it in the root 
login_frame = tk.Frame(
    root,
    bg="#101F33"
)

login_frame.pack(fill="both", expand=True)

login_card = tk.Frame(
    login_frame,
    bg="#203A56",
    padx=50,
    pady=35
)

login_card.place(
    relx=0.5,
    rely=0.5,
    anchor="center"
)
# create the next page that comes after logging in
dashboard_frame = tk.Frame(
    root,
    bg="#172B42"
)


# Welcome message
title = tk.Label(
    login_card,
    text="MedGuard",
    font=("Arial", 26, "bold"),
    bg="#203A56",
    fg="white"
)

title.pack(pady=(10, 5))

subtitle = tk.Label(
    login_card,
    text="Medical Data Security System",
    font=("Arial", 11),
    bg="#203A56",
    fg="#B8C9D9"
)

subtitle.pack(pady=(0, 25))

# user name massage 
username_label = tk.Label(
    login_card,
    text="Username",
    font=("Arial", 12),
    bg="#203A56",
    fg="white"
)

username_label.pack()

# where the user enter the username 
username_entry = tk.Entry(
    login_card,
    font=("Arial", 12)
)

username_entry.pack(pady=10, ipady=7)

# password massage
password_label = tk.Label(
    login_card,
    text="Password",
    font=("Arial", 12),
    bg="#203A56",
    fg="white"
)

password_label.pack(pady=5)

# where the user enter the password 
password_entry = tk.Entry(
    login_card,
    font=("Arial", 12),
    show="*" # make the letters show as *
)

password_entry.pack(pady=10, ipady=7)

# create the massege after loging
message_label = tk.Label(
    login_card,
    text="",
    font=("Arial", 10),
    bg="#203A56",
    fg="white",
    wraplength=300,
    justify="center",
    height=2
)

message_label.pack(pady=10)

def clear_fields():
    username_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)
    message_label.config(text="")



current_username = None  # Variable to store the current logged-in username


def show_patients():
    doctor_username = current_username

    doctor_patients = get_patients_for_doctor(doctor_username)

    patient_text = "My Patients:\n"

    for patient in doctor_patients:
        patient_text += f"{patient['patient_id']} - {patient['patient_name']}\n"

    patients_list.config(text=patient_text)


# function that handles the login process 
def handle_login():
    global current_username
  
    result = login(  # call the login function from auth/login.py and pass the required arguments
        username_entry,
        password_entry,
        message_label
    )

    if result is None:
        return

    username, role = result
    current_username = username

    login_frame.pack_forget()
    dashboard_frame.pack(fill="both", expand=True)

    doctor_frame.pack_forget()
    admin_frame.pack_forget()

    if role == "doctor":
         doctor_frame.pack(fill="both", expand=True)

    elif role == "security_admin":
        admin_frame.pack(fill="both", expand=True)

def logout():
    global current_username

    current_username = None

    patients_list.config(text="")  # Clear the patients list when logging out

    dashboard_frame.pack_forget()
    login_frame.pack(fill="both", expand=True)

    clear_fields()  # Clear the username and password fields when logging out

# Create the doctor dashboard
doctor_frame, patients_list = create_doctor_dashboard(
    dashboard_frame,
    show_patients,
    logout
)


admin_frame, admin_title, logs_button, permissions_button, admin_logout_button = create_admin_dashboard(
    dashboard_frame,
    change_role,
    logout
)


# create the button 
login_button = tk.Button(
    login_card,
    text="LOGIN",
    font=("Arial", 12, "bold"),
    bg="#2878A8",
    fg="white",
    activebackground="#3498C9",
    activeforeground="white",
    width=25,
    relief="flat",
    cursor="hand2",
    command=handle_login
)

login_button.pack(pady=(20, 10), ipady=7)

# button that clear the username and the password 
clear_button = tk.Button(
    login_card,
    text="Clear",
    font=("Arial", 11),
    bg="#526579",
    fg="white",
    activebackground="#657D94",
    activeforeground="white",
    width=25,
    relief="flat",
    cursor="hand2",
    command=clear_fields
)

clear_button.pack(pady=5, ipady=5)

# Run the application
root.mainloop()

 