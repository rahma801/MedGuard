import bcrypt


def hash_password(password):
    password_bytes = password.encode("utf-8")

    hashed = bcrypt.hashpw(
        password_bytes,
        bcrypt.gensalt() # create a salt and add it to the password so two identical passwords will have different hashes
    )

    return hashed.decode("utf-8") # convert the hashed password to string so it can be stored in the mysql

def verify_password(password, stored_hash):
    password_bytes = password.encode("utf-8")
    hash_bytes = stored_hash.encode("utf-8") # convert the stored hash to bytes because its stored as a string in the mysql

    return bcrypt.checkpw(password_bytes, hash_bytes)