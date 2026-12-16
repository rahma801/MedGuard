from database.users import get_user_by_username
from security.passwords import verify_password
from database.logs import add_access_log
import time

failed_attempts = {}
locked_until = {}

MAX_ATTEMPTS = 5
LOCK_DURATION = 60

def login(username_entry, password_entry, message_label):
    username = username_entry.get()
    password = password_entry.get()

    current_time = time.time()

    # Check if the account is locked
    if username in locked_until:
        if current_time < locked_until[username]:
            remaining = int(locked_until[username] - current_time) + 1

            message_label.config(
                text=f"Account locked. Try again in {remaining} seconds.",
                fg="red"
            )
            return None
        else:
            del locked_until[username]
            failed_attempts[username] = 0

    user = get_user_by_username(username)

    if user and verify_password(password, user["password"]):
        role = user["role"]

        failed_attempts[username] = 0

        add_access_log(
            username,
            f"Logged in successfully as {role}"
        )

        return username, role

    else:
        failed_attempts[username] = (
            failed_attempts.get(username, 0) + 1
        )
 
        if user:
            add_access_log(username, "Failed login attempt")
        else:
            add_access_log(
                None,
                f"Failed login attempt for unknown user: {username}"
            )

        if failed_attempts[username] >= MAX_ATTEMPTS:
             locked_until[username] = time.time() + LOCK_DURATION

             if user:
                add_access_log(username, "Account temporarily locked")

             message_label.config(
                text="Account locked for 60 seconds!",
                fg="red"
            )

        elif failed_attempts[username] >= 3:
            add_access_log(
                username if user else None,
                "Security warning: Multiple failed login attempts"
            )

            message_label.config(
                text="Security Warning: Multiple failed login attempts detected!",
                fg="orange"
            )

        else:
            message_label.config(
                text="Invalid username or password!",
                fg="red"
            )
            

        return None


