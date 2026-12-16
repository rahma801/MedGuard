import tkinter as tk


def create_doctor_dashboard(parent, show_patients, logout):

    doctor_frame = tk.Frame(
        parent,
        bg="#101F33"
    )

    # Main card
    doctor_card = tk.Frame(
        doctor_frame,
        bg="#203A56",
        padx=40,
        pady=30
    )

    doctor_card.place(
        relx=0.5,
        rely=0.5,
        anchor="center"
    )

    # Dashboard title
    doctor_title = tk.Label(
        doctor_card,
        text="Doctor Dashboard",
        font=("Arial", 22, "bold"),
        bg="#203A56",
        fg="white"
    )

    doctor_title.pack(pady=(10, 5))

    # Subtitle
    subtitle = tk.Label(
        doctor_card,
        text="Welcome to your medical workspace",
        font=("Arial", 10),
        bg="#203A56",
        fg="#B8C9D9"
    )

    subtitle.pack(pady=(0, 25))

    # Patients display area
    patients_list = tk.Label(
        doctor_card,
        text="Your patients will appear here",
        font=("Arial", 12),
        bg="#172B42",
        fg="white",
        justify="left",
        width=35,
        height=6,
        anchor="nw",
        padx=15,
        pady=15
    )

    patients_list.pack(pady=15)

    # My Patients button
    patients_button = tk.Button(
       doctor_card,
        text="My Patients",
        font=("Arial", 12, "bold"),
        bg="#2878A8",
        fg="white",
        activebackground="#3498C9",
        activeforeground="white",
        width=25,
        relief="flat",
        cursor="hand2",
        command=show_patients
    )

    patients_button.pack(pady=10, ipady=6)

    # Logout button
    logout_button = tk.Button(
        doctor_card,
        text="Logout",
        font=("Arial", 11),
        bg="#526579",
        fg="white",
        activebackground="#657D94",
        activeforeground="white",
        width=25,
        relief="flat",
        cursor="hand2",
        command=logout
    )

    logout_button.pack(pady=5, ipady=5)

    return doctor_frame, patients_list



