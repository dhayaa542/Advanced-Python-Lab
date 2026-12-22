import re
import streamlit as st
import pandas as pd

FILE = "students.txt"

def validate(sid, name, email, phone):                       # regex check
    checks = [(r"S\d{3}", sid, "ID must be like S101"),
              (r"[A-Za-z ]+", name, "Name must have only letters"),
              (r"[\w.]+@\w+\.[a-z]{2,}", email, "Invalid email"),
              (r"[6-9]\d{9}", phone, "Phone must be 10 digits")]
    for pattern, value, msg in checks:
        if not re.fullmatch(pattern, value):
            return msg

def create_file():                                           # mode "w"
    names = ["Arun", "Meera", "Rahul", "Priya", "Karthik", "Divya", "Vikram", "Sneha"]
    rows = [f"S10{i+1},{n},{n.lower()}@gmail.com,987654321{i}\n" for i, n in enumerate(names)]
    f = open(FILE, "w")
    f.writelines(rows)                                       # writelines()
    f.close()                                                # close()

def read_records():                                          # mode "r"
    with open(FILE, "r") as f:
        return [l.strip().split(",") for l in f.readlines()] # readlines()

def append_record(rec):                                      # mode "a"
    with open(FILE, "a") as f:
        f.write(",".join(rec) + "\n")                        # write()
        return f.tell()                                      # tell()

def search_record(sid):
    with open(FILE, "r") as f:
        line = f.readline()                                  # readline()
        while line:
            if line.startswith(sid + ","):
                return line.strip().split(",")
            line = f.readline()

def update_record(sid, rec):                                 # mode "r+"
    with open(FILE, "r+") as f:
        lines = f.readlines()
        new = [",".join(rec) + "\n" if l.startswith(sid + ",") else l for l in lines]
        f.seek(0)                                            # seek()
        f.writelines(new)
        f.truncate()
    return new != lines

def delete_record(sid):                                      # mode "r+"
    with open(FILE, "r+") as f:
        lines = f.readlines()
        new = [l for l in lines if not l.startswith(sid + ",")]
        f.seek(0)
        f.writelines(new)
        f.truncate()
    return len(new) < len(lines)

def backup_file():                                           # mode "w+"
    with open(FILE, "r") as src, open("backup.txt", "w+") as b:
        b.write(src.read())                                  # read()
        b.seek(0)
        return len(b.readlines())


# ---------------- Streamlit UI ----------------
st.title("Student File Manager")
cols = ["ID", "Name", "Email", "Phone"]
menu = st.sidebar.radio("Menu", ["Create", "View", "Add", "Search", "Update", "Delete", "Backup"])

try:
    if menu == "Create" and st.button("Create File"):
        create_file()
        st.success("File created with 8 records")

    elif menu == "View":
        st.dataframe(pd.DataFrame(read_records(), columns=cols))

    elif menu in ["Add", "Update"]:
        rec = [st.text_input(c) for c in cols]               # 4 input boxes
        if st.button(menu):
            error = validate(*rec)
            if error:
                st.error(error)
            elif menu == "Add":
                if search_record(rec[0]):
                    st.error("ID already exists")
                else:
                    st.success(f"Added (file size: {append_record(rec)} bytes)")
            else:
                if update_record(rec[0], rec):
                    st.success("Updated")
                else:
                    st.error("ID not found")

    elif menu in ["Search", "Delete"]:
        sid = st.text_input("Enter ID")
        if st.button(menu):
            if menu == "Search":
                rec = search_record(sid)
                if rec:
                    st.table(pd.DataFrame([rec], columns=cols))
                else:
                    st.error("Not found")
            else:
                if delete_record(sid):
                    st.success("Deleted")
                else:
                    st.error("ID not found")

    elif menu == "Backup" and st.button("Create Backup"):
        st.success(f"Backup created: {backup_file()} records copied")

except FileNotFoundError:                                    # exception handling
    st.error("File not found. Create the file first.")
except Exception as e:
    st.error(f"Error: {e}")

    # streamlit run lab_7.py