import mysql.connector
from datetime import date
import os

 # DATABASE CONNECTION
# ------------------------------------------------------------
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="yourpassword",
    database="notesdb"
)
cur = con.cursor()

# ------------------------------------------------------------
# FUNCTION : ADD NEW NOTE
# ------------------------------------------------------------
def add_note():
    title = input("Enter Note Title: ")
    subject = input("Enter Subject: ")
    content = input("Enter Note Content:\n")

    filename = title.replace(" ", "_") + ".txt"

    # File Handling
    with open(filename, "w") as f:
        f.write(content)

    # MySQL Insert
    q = """
    INSERT INTO notes (title, subject, filename, created_on)
    VALUES (%s, %s, %s, %s)
    """
    data = (title, subject, filename, date.today())
    cur.execute(q, data)
    con.commit()

    print("Note Added Successfully!\n")

# ------------------------------------------------------------
# FUNCTION : VIEW ALL NOTES
# ------------------------------------------------------------
def view_notes():
    cur.execute("SELECT * FROM notes")
    rows = cur.fetchall()

    print("\n===== ALL NOTES =====")
    for r in rows:
        print(
            f"ID: {r[0]}, Title: {r[1]}, Subject: {r[2]}, "
            f"File: {r[3]}, Date: {r[4]}"
        )
    print()

# ------------------------------------------------------------
# FUNCTION : SEARCH NOTE BY TITLE OR SUBJECT
# ------------------------------------------------------------
def search_note():
    key = input("Enter title or subject to search: ")

    q = "SELECT * FROM notes WHERE title=%s OR subject=%s"
    cur.execute(q, (key, key))
    rows = cur.fetchall()

    if rows:
        for r in rows:
            print(f"\nTitle: {r[1]}")
            print(f"Subject: {r[2]}")
            print(f"Date: {r[4]}")
            print("\n--- NOTE CONTENT ---")

            with open(r[3], "r") as f:
                print(f.read())

            print("----------------------\n")
    else:
        print("No Note Found!\n")

# ------------------------------------------------------------
# FUNCTION : UPDATE NOTE CONTENT
# ------------------------------------------------------------
def update_note():
    nid = int(input("Enter Note ID to update: "))

    cur.execute("SELECT filename FROM notes WHERE id=%s", (nid,))
    row = cur.fetchone()

    if row:
        filename = row[0]
        print("Enter new updated content:\n")
        newcontent = input()

        with open(filename, "w") as f:
            f.write(newcontent)

        print("Note Updated Successfully!\n")
    else:
        print("Note ID Not Found!\n")

# ------------------------------------------------------------
# FUNCTION : DELETE NOTE COMPLETELY
# ------------------------------------------------------------
def delete_note():
    nid = int(input("Enter Note ID to delete: "))

    cur.execute("SELECT filename FROM notes WHERE id=%s", (nid,))
    row = cur.fetchone()

    if row:
        filename = row[0]

        # Delete File
        os.remove(filename)

        # Delete from MySQL
        cur.execute("DELETE FROM notes WHERE id=%s", (nid,))
        con.commit()

        print("Note Deleted Successfully!\n")
    else:
        print("Note ID Not Found!\n")

# ------------------------------------------------------------
# MAIN MENU LOOP
# ------------------------------------------------------------
while True:
    print("\n=========== NOTES ORGANISER ===========")
    print("1. Add Note")
    print("2. View All Notes")
    print("3. Search Note")
    print("4. Update Note")
    print("5. Delete Note")
    print("6. Exit")
    print("=======================================")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:
        add_note()
    elif choice == 2:
        view_notes()
    elif choice == 3:
        search_note()
    elif choice == 4:
        update_note()
    elif choice == 5:
        delete_note()
    elif choice == 6:
        print("Exiting... Thank You!")
        break
    else:
        print("Invalid Choice! Try Again.")
