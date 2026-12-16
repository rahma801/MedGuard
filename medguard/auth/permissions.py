from database.users import update_user_role, get_user_by_username


def change_role(username):
    if username == "admin":
        return

    user = get_user_by_username(username)

    if user["role"] == "doctor":
        new_role = "security_admin"
    else:
        new_role = "doctor"

    update_user_role(username, new_role)