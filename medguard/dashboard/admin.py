import tkinter as tk

from database.logs import get_access_logs
from database.users import get_all_users


def create_admin_dashboard(parent, change_role, logout):

    # Main dashboard frame
    admin_frame = tk.Frame(
        parent,
        bg="#101F33"
    )

    # Main card
    admin_card = tk.Frame(
        admin_frame,
        bg="#203A56",
        padx=50,
        pady=35
    )

    admin_card.place(
        relx=0.5,
        rely=0.5,
        anchor="center"
    )

    # Dashboard title
    admin_title = tk.Label(
        admin_card,
        text="Security Administrator",
        font=("Arial", 21, "bold"),
        bg="#203A56",
        fg="white"
    )

    admin_title.pack(pady=(10, 5))

    # Subtitle
    subtitle = tk.Label(
        admin_card,
        text="Security and Access Control Center",
        font=("Arial", 10),
        bg="#203A56",
        fg="#B8C9D9"
    )

    subtitle.pack(pady=(0, 25))

    # Access Logs button
    logs_button = tk.Button(
        admin_card,
        text="Access Logs",
        font=("Arial", 12, "bold"),
        bg="#2878A8",
        fg="white",
        activebackground="#3498C9",
        activeforeground="white",
        width=25,
        relief="flat",
        cursor="hand2",
        command=lambda: show_access_logs(
            admin_frame,
            admin_card
             
        )
    )

    logs_button.pack(pady=10, ipady=6)

    # Manage Permissions button
    permissions_button = tk.Button(
        admin_card,
        text="Manage Permissions",
        font=("Arial", 12, "bold"),
        bg="#2878A8",
        fg="white",
        activebackground="#3498C9",
        activeforeground="white",
        width=25,
        relief="flat",
        cursor="hand2",
        command=lambda: show_permissions(
            admin_frame,
            admin_card,
            change_role
        )
    )

    permissions_button.pack(pady=10, ipady=6)

    # Logout button
    admin_logout_button = tk.Button(
        admin_card,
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

    admin_logout_button.pack(pady=10, ipady=5)

    return (
        admin_frame,
        admin_title,
        logs_button,
        permissions_button,
        admin_logout_button
    )

def show_access_logs(admin_frame, admin_card ):

    # Hide the main dashboard
    admin_card.place_forget()

    # Get logs from database
    logs = get_access_logs()
     
    
    logs_text = ""

    for log in logs:
        logs_text += (
            f"User: {log['username']}\n"
            f"Action: {log['action']}\n"
            f"Time: {log['log_time']}\n"
            "------------------------------\n"
        )

    # Logs page
    logs_frame = tk.Frame(
        admin_frame,
        bg="#101F33"
    )
    logs_frame.pack(fill="both", expand=True)

    logs_card = tk.Frame(
        logs_frame,
        bg="#203A56",
        padx=25,
        pady=20
    )
    logs_card.place(
    relx=0.5,
    rely=0.5,
    anchor="center"
    )

     # Logs title
    logs_title = tk.Label(
        logs_card,
        text="Access Logs",
        font=("Arial", 20, "bold"),
        bg="#203A56",
        fg="white"
    )

    logs_title.pack(pady=(5, 15))

    # Scrollable area
    content_frame = tk.Frame(
    logs_card,
    bg="#203A56"
    )

    content_frame.pack(
    fill="both",
    expand=True
    )

    logs_text_widget = tk.Text(
    content_frame,
    font=("Arial", 11),
    bg="#172B42",
    fg="white",
    relief="flat",
    wrap="word",
    width=55,
    height=15,
    padx=15,
    pady=15
   )

    logs_text_widget.pack(
    side="left",
    fill="both",
    expand=True
    )

    scrollbar = tk.Scrollbar(
    content_frame,
    orient="vertical",
    command=logs_text_widget.yview
    )

    scrollbar.pack(
    side="right",
    fill="y"
    )

    logs_text_widget.configure(
    yscrollcommand=scrollbar.set
    )

    logs_text_widget.insert(
    "1.0",
    logs_text if logs_text else "No access logs available."
    )

    logs_text_widget.config(
    state="disabled"
    )


     # Back button
    back_button = tk.Button(
        logs_card,
        text="Back",
        font=("Arial", 11, "bold"),
        bg="#526579",
        fg="white",
        activebackground="#657D94",
        activeforeground="white",
        width=20,
        relief="flat",
        cursor="hand2",
        command=lambda: [
            logs_frame.destroy(),
            admin_card.place(
                relx=0.5,
                rely=0.5,
                anchor="center"
            )
        ]
    )

    back_button.pack(pady=(15, 5))

     


# Global variable for permissions frame
permissions_frame = None


def show_permissions(admin_frame, admin_card, change_role):

    global permissions_frame

    # Hide the main dashboard
    admin_card.place_forget()

    # Destroy previous permissions page if it exists
    if permissions_frame is not None and permissions_frame.winfo_exists():
        permissions_frame.destroy()

    # Create permissions page
    permissions_frame = tk.Frame(
        admin_frame,
        bg="#101F33"
          )

    permissions_card = tk.Frame(
        permissions_frame,
        bg="#203A56",
        padx=35,
        pady=25
    )

    permissions_card.place(
        relx=0.5,
        rely=0.5,
        anchor="center"
    )

    # Page title
    permissions_title = tk.Label(
        permissions_card,
        text="Manage Permissions",
        font=("Arial", 20, "bold"),
        bg="#203A56",
        fg="white"
    )

    permissions_title.pack(pady=(5, 15))

     # Get updated users from database
    users = get_all_users()

    for user_data in users:

        username = user_data["username"]
        role = user_data["role"]

        user_frame = tk.Frame(
            permissions_card,
            bg="#172B42",
            padx=15,
            pady=10
        )

        user_frame.pack(fill="x", pady=6)

        user_label = tk.Label(
            user_frame,
            text=f"{username}  |  {role}",
            font=("Arial", 11, "bold"),
            bg="#172B42",
            fg="white",
            width=25,
            anchor="w"
        )

        user_label.pack(side="left", padx=5)

        change_button = tk.Button(
            user_frame,
            text="Change Role",
            font=("Arial", 10, "bold"),
            bg="#2878A8",
            fg="white",
            activebackground="#3498C9",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=lambda u=username: (
                change_role(u),
                show_permissions(
                    admin_frame,
                    admin_card,
                    change_role
                )
            )
        )

        change_button.pack(side="right", padx=5)

    # Back button
    back_button = tk.Button(
        permissions_card,
        text="Back",
        font=("Arial", 11, "bold"),
        bg="#526579",
        fg="white",
        activebackground="#657D94",
        activeforeground="white",
        width=20,
        relief="flat",
        cursor="hand2",
        command=lambda: [
            permissions_frame.destroy(),
            admin_card.place(
                relx=0.5,
                rely=0.5,
                anchor="center"
            )
        ]
    )

    back_button.pack(pady=(15, 5))

    permissions_frame.pack(fill="both", expand=True)





