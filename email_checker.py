
def is_valid_email(email):

    email = email.strip().lower()

    if email == "":
        return "Email cannot be empty"
    else:
        if email.count("@") == 1:
            username, domain = email.split("@")
            if 8 <= len(email) <= 254:
                if username and "." in domain and not domain.startswith(".") and not domain.endswith("."):
                        if email[0].isalnum() and email[-1].isalnum():
                            return "Email is Valid"
                        else:
                            return "Email must start and end with a number or letter."
                else:
                    return "Email format is invalid."
            else:
                return "Email length must be at 8 characters"
        else:
            return "Email must contain only one '@'."
