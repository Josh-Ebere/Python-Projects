email = input("Email: ")
email = email.strip()

if len(email) <= 254 and email != "":
    if "@" in email and "." in email:
        if email.endswith((".com", ".org", ".net")):
            if email[0].isalnum() and email[-1].isalnum():
                if email.count("@") == 1:
                    print(email)
else:
    print("Invalid Email")

def clean_and_split_email(email):
    cl_email = email.strip().lower()
    username, domain = cl_email.split("@")

    return {"username": username, "domain": domain}


email = "josh.goziebere@gmail.com"

print(clean_and_split_email(email))