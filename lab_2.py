import re

while True:
    print("\n--- Student Registration ---")

    name = input("Name: ")
    if re.fullmatch(r"[A-Za-z ]+", name):                    # fullmatch()
        print("Valid name")
    else:
        print("Error: name must have only letters and spaces")

    reg = input("Register number (7 digits): ")
    if re.compile(r"\d{7}").fullmatch(reg):                  
        print("Valid register number")
    else:
        print("Error: register number must be exactly 7 digits")

    email = input("Email: ")
    if re.match(r"[\w.]+@\w+\.[a-z]{2,}$", email):           # match()
        print("Valid email")
    else:
        print("Error: email must be like name@gmail.com")

    phone = re.sub(r"[ -]", "", input("Phone: "))           
    if re.fullmatch(r"[6-9]\d{9}", phone):
        print("Valid phone")
    else:
        print("Error: phone must be 10 digits starting with 6-9")

    dob = input("DOB (DD/MM/YYYY): ")
    if re.search(r"^\d{2}/\d{2}/\d{4}$", dob):               # search()
        print("Valid DOB")
    else:
        print("Error: DOB must be in DD/MM/YYYY format")

    pwd = input("Password: ")
    if len(re.findall(r"\d", pwd)) >= 1 and len(pwd) >= 8:   # findall()
        print("Valid password")
    else:
        print("Error: password needs 8+ characters and at least 1 digit")

    if input("\nCheck again? (y/n): ") != "y":               # repeat until exit
        print("Bye!")
        break