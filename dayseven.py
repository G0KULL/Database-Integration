import sqlite3

def table_create():
    conn=sqlite3.connect('con.db')
    cursor = conn.cursor()
    cursor.execute('''
                CREATE TABLE IF NOT EXISTS con (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    phone TEXT NOT NULL,
                    email TEXT)'''
    )
    conn.commit()
    conn.close()


def contact_add(name,phone,email):
    conn=sqlite3.connect('con.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO con (name, phone, email) VALUES (?, ?, ?)", 
                (name, phone, email))

    conn.commit()
    conn.close()
    print(f"{name} added successfully")

def view_contact():
    conn= sqlite3.connect('con.db')
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM con"
    )
    rows = cursor.fetchall()
    conn.close()
    print(f"--Contact list--")
    for row in rows:
        print(f"Id:{row[0]},\nName:{row[1]},\nPhone:{row[2]},\nEmail:{row[3]}")

def search_contact(keyword):
    conn =sqlite3.connect('con.db')
    cursor =conn.cursor()
    cursor.execute(
        'SELECT * FROM con WHERE name LIKE ? OR phone LIKE ? OR email LIKE ?',(f"%{keyword}%",f"%{keyword}%",f"%{keyword}%")
    )
    rows = cursor.fetchall()
    conn.close
    for row in rows:
        if keyword in row:
            print(f"Id:{row[0]},\nName:{row[1]},\nPhone:{row[2]},\nEmail:{row[3]}")
        else:
            print(f"{keyword} Not found")


def update_contact(contact_id,name,phone,email):
    conn = sqlite3.connect('con.db')
    cursor = conn.cursor()
    cursor.execute(
        'UPDATE con SET name=?,phone=?,email=? WHERE id=?',(name,phone,email,contact_id)
    )
    conn.commit()
    conn.close()
    print(f"Contact id :{contact_id} is updated")

def delete_contact(contact_id):
    conn = sqlite3.connect('con.db')
    cursor = conn.cursor()
    cursor.execute(
        'DELETE FROM con WHERE id=?',(contact_id)
    )
    conn.commit()
    conn.close()
    print(f"Contact id :{contact_id} deleted successfully")

def main():
    table_create()
    while True:
        print("\n---Contact Management System---\n1.Add contact\n2.View contact\n3.Search contact\n4.Update contact\n5.Delete contact")
        choice = int(input('Enter your choice:'))
        if choice == 1:
            name = input("Enter Name:")
            phone= input("Enter Phone Number:")
            email = input('Enter Email:')
            contact_add(name,phone,email)
        elif choice==2:
            view_contact()
        elif choice==3:
            keyword = input("Enter the keyword to search :")
            search_contact(keyword)
        elif choice==4:
            contact_id = input('Enter the id to update :')
            name = input("Enter the name to update:")
            phone = input("Enter the phone number to update:")
            email = input("Enter the email to update :")
            update_contact(contact_id,name,phone,email)
        elif choice ==5:
            contact_id = input('Enter the contact id for delete :')
            delete_contact(contact_id)
        else:
            print('Invalid choice')


if __name__ == '__main__':
    main()