import psycopg2

# =======================
# CONNECT TO DATABASE
# =======================
conn = psycopg2.connect(
    dbname="phonebook",
    user="postgres",
    password="1234",   # <-- поменяй на свой пароль
    host="localhost",
    port="5432"
)

cur = conn.cursor()

# =======================
# ADD CONTACT
# =======================
def add_contact():
    name = input("Name: ")
    email = input("Email: ")
    birthday = input("Birthday (YYYY-MM-DD): ")

    cur.execute(
        "INSERT INTO contacts(name, email, birthday) VALUES (%s, %s, %s)",
        (name, email, birthday)
    )
    conn.commit()
    print("Contact added!")

# =======================
# SHOW SIMPLE CONTACTS
# =======================
def show_contacts():
    cur.execute("SELECT * FROM contacts")
    for row in cur.fetchall():
        print(row)

# =======================
# SHOW FULL (JOIN)
# =======================
def show_full():
    cur.execute("""
        SELECT c.id, c.name, c.email, c.birthday,
               p.phone, p.type,
               g.name as group_name
        FROM contacts c
        LEFT JOIN phones p ON c.id = p.contact_id
        LEFT JOIN groups g ON c.group_id = g.id
    """)

    for row in cur.fetchall():
        print(row)

# =======================
# SEARCH CONTACT
# =======================
def search_contact():
    q = input("Search name/email: ")

    cur.execute("""
        SELECT * FROM contacts
        WHERE name ILIKE %s OR email ILIKE %s
    """, ('%' + q + '%', '%' + q + '%'))

    for row in cur.fetchall():
        print(row)

# =======================
# ADD PHONE
# =======================
def add_phone():
    contact_id = input("Contact ID: ")
    phone = input("Phone: ")
    ptype = input("Type (home/work/mobile): ")

    cur.execute(
        "INSERT INTO phones(contact_id, phone, type) VALUES (%s, %s, %s)",
        (contact_id, phone, ptype)
    )
    conn.commit()
    print("Phone added!")

# =======================
# FILTER BY GROUP
# =======================
def filter_by_group():
    group = input("Group name: ")

    cur.execute("""
        SELECT c.name, g.name
        FROM contacts c
        JOIN groups g ON c.group_id = g.id
        WHERE g.name ILIKE %s
    """, ('%' + group + '%',))

    for row in cur.fetchall():
        print(row)

# =======================
# MENU
# =======================
while True:
    print("\n===== PHONEBOOK =====")
    print("1 - Show contacts")
    print("2 - Add contact")
    print("3 - Search")
    print("4 - Add phone")
    print("5 - Show full contacts")
    print("6 - Filter by group")
    print("7 - Exit")

    choice = input("> ")

    if choice == "1":
        show_contacts()

    elif choice == "2":
        add_contact()

    elif choice == "3":
        search_contact()

    elif choice == "4":
        add_phone()

    elif choice == "5":
        show_full()

    elif choice == "6":
        filter_by_group()

    elif choice == "7":
        break

conn.close()

import psycopg2
import json

conn = psycopg2.connect(
    dbname="phonebook",
    user="postgres",
    password="1234",  # <-- свой пароль
    host="localhost",
    port="5432"
)

cur = conn.cursor()

# ======================
# SHOW CONTACTS
# ======================
def show_contacts():
    cur.execute("SELECT * FROM contacts")
    for row in cur.fetchall():
        print(row)

# ======================
# ADD CONTACT
# ======================
def add_contact():
    name = input("Name: ")
    email = input("Email: ")
    birthday = input("Birthday (YYYY-MM-DD): ")

    cur.execute(
        "INSERT INTO contacts(name,email,birthday) VALUES (%s,%s,%s)",
        (name,email,birthday)
    )
    conn.commit()

# ======================
# SEARCH
# ======================
def search():
    q = input("Search: ")

    cur.execute("""
        SELECT * FROM contacts
        WHERE name ILIKE %s OR email ILIKE %s
    """, ('%' + q + '%', '%' + q + '%'))

    for row in cur.fetchall():
        print(row)

# ======================
# EXPORT JSON
# ======================
def export_json():
    cur.execute("""
        SELECT name,email,birthday FROM contacts
    """)

    data = cur.fetchall()

    result = []
    for r in data:
        result.append({
            "name": r[0],
            "email": r[1],
            "birthday": str(r[2])
        })

    with open("contacts.json", "w") as f:
        json.dump(result, f, indent=4)

    print("Export done")

# ======================
# IMPORT JSON
# ======================
def import_json():
    with open("contacts.json", "r") as f:
        data = json.load(f)

    for item in data:
        cur.execute("""
            INSERT INTO contacts(name,email,birthday)
            VALUES (%s,%s,%s)
        """, (item["name"], item["email"], item["birthday"]))

    conn.commit()

# ======================
# MENU
# ======================
while True:
    print("\n1 - Show")
    print("2 - Add")
    print("3 - Search")
    print("4 - Export JSON")
    print("5 - Import JSON")
    print("6 - Exit")

    choice = input("> ")

    if choice == "1":
        show_contacts()
    elif choice == "2":
        add_contact()
    elif choice == "3":
        search()
    elif choice == "4":
        export_json()
    elif choice == "5":
        import_json()
    elif choice == "6":
        break

conn.close()

def show_full():
    cur.execute("""
        SELECT c.name, c.email, c.birthday,
               p.phone, p.type
        FROM contacts c
        LEFT JOIN phones p ON c.id = p.contact_id
    """)

    for row in cur.fetchall():
        print(row)
        
        
        
def add_phone():
    cid = input("Contact ID: ")
    phone = input("Phone: ")
    t = input("Type: ")

    cur.execute(
        "INSERT INTO phones(contact_id, phone, type) VALUES (%s,%s,%s)",
        (cid, phone, t)
    )
    conn.commit()
     def filter_group():
    g = input("Group: ")

    cur.execute("""
        SELECT c.name, g.name
        FROM contacts c
        JOIN groups g ON c.group_id = g.id
        WHERE g.name ILIKE %s
    """, ('%' + g + '%',))

    for row in cur.fetchall():
        print(row)