import sys
import json
from datetime import date, timedelta

# Global counters
Book_ID = 101
Member_ID = 1
Administrator_ID = 1

# Data structures
bookslist = {
    'books': {
        "101": {"Book ID": 101, "Book title": "Python", "Book price": 1500, "Author": "John", "Quantity": 5},
        "102": {"Book ID": 102, "Book title": "Networking", "Book price": 1800, "Author": "Tanenbaum", "Quantity": 3}
    },
    'members': {},
    'Administrator': {}
}
toreturn = {}
updatebook = ['Book ID', 'Book title', 'Book price', 'Author', 'Quantity']

# ---------- Input Helpers ----------
def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Number must be positive")
        except ValueError:
            print("Enter a valid number")

def get_exit(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value in [0, 1]:
                return value
            print("Enter 0 or 1 only")
        except ValueError:
            print("Enter a valid number")

def get_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty")

def Available(id, dict_type):
    return str(id) in bookslist[dict_type]

def toupper(text):
    return text.capitalize()

# ---------- Menu Functions ----------
def Menu():
    while True:
        print('==============LIBRARY MANAGEMENT SYSTEM==============')
        while True:
            ans = get_positive_int('Enter membership type / 1.Normal member 2.Administrator: ')
            if ans in [1, 2]:
                if ans == 1:
                    Member_menu()
                    break
                else:
                    Administrator_menu()
                    break
            print('Invalid input')

def Administrator_menu():
    while True:
        print('''\nAdministrator Menu:
1.Add book
2.Update book
3.Delete book
4.View book
5.Issue book
6.Return book
7.View users
8.Add member
9.Remove member
10.Exit''')
        ans = get_positive_int('Enter your choice: ')
        if ans == 1: Add_book(2)
        elif ans == 2: Update_book(2)
        elif ans == 3: Delete_book(2)
        elif ans == 4: View_books(2)
        elif ans == 5: Book_issue(2)
        elif ans == 6: Book_return(2)
        elif ans == 7: View_users(2)
        elif ans == 8: Add_member(2)
        elif ans == 9: Remove_member(2)
        elif ans == 10: return
        else: print('Invalid input')

def Member_menu():
    while True:
        print('''\nMember Menu:
1.View book
2.Borrow book
3.Return book
4.Register
5.Delete membership
6.Change membership type
7.Exit''')
        ans = get_positive_int('Enter your choice: ')
        if ans == 1: View_books(1)
        elif ans == 2: Book_issue(1)
        elif ans == 3: Book_return(1)
        elif ans == 4: Add_member(1)
        elif ans == 5: Remove_member(1)
        elif ans == 6: Menu()
        elif ans == 7: sys.exit()
        else: print('Invalid input')

# ---------- Book Functions ----------
def Add_book(x):
    global Book_ID
    while True:
        print("\nAdding a new book")
        book_title = get_text('Book title: ')
        book_price = get_positive_int('Book price: ')
        author = get_text('Author name: ')
        quantity = get_positive_int('Quantity: ')
        bookslist['books'][str(Book_ID)] = {
            'Book ID': Book_ID,
            'Book title': book_title,
            'Book price': book_price,
            'Author': author,
            'Quantity': quantity
        }
        print(f"\nBook added successfully:\n{bookslist['books'][str(Book_ID)]}")
        Book_ID += 1
        save_data()
        if get_exit('Add another book? (1=Yes / 0=No): ') == 0:
            if get_exit('Main menu? (1=Yes / 0=Exit): ') == 1:
                if x == 1: Member_menu()
                else: Administrator_menu()
            return

def Update_book(x):
    while True:
        print("\nCurrent Books:")
        print("ISBN  | Title      | Price  | Author    | Qty")
        print("-"*50)
        for k, info in bookslist['books'].items():
            print(f"{k:<5}| {info['Book title']:<10}| {info['Book price']:<7}| {info['Author']:<9}| {info['Quantity']}")
        field = get_positive_int('Field to update (1.Title,2.Price,3.Author,4.Quantity): ')
        if field not in [1,2,3,4]: continue
        updateID = get_positive_int('Enter ISBN of the book: ')
        if not Available(updateID, 'books'):
            print('Invalid ISBN'); continue
        value = get_text('Enter new value: ')
        if field in [2,4]: value = int(value)
        bookslist['books'][str(updateID)][updatebook[field]] = value
        print(f"\nUpdated Book: {bookslist['books'][str(updateID)]}")
        save_data()
        if get_exit('Update another book? (1=Yes / 0=No): ') == 0:
            if get_exit('Main menu? (1=Yes / 0=Exit): ') == 1:
                if x == 1: Member_menu()
                else: Administrator_menu()
            return

def Delete_book(x):
    global Book_ID
    while True:
        print("\nBooks List:")
        print("ISBN  | Title      | Price  | Author    | Qty")
        print("-"*50)
        for k, info in bookslist['books'].items():
            print(f"{k:<5}| {info['Book title']:<10}| {info['Book price']:<7}| {info['Author']:<9}| {info['Quantity']}")
        delID = get_positive_int('Enter ISBN to delete: ')
        if not Available(delID,'books'):
            print("Book not found"); continue
        del bookslist['books'][str(delID)]
        Book_ID -= 1
        print('Book deleted successfully')
        save_data()
        if get_exit('Delete another book? (1=Yes / 0=No): ') == 0:
            if get_exit('Main menu? (1=Yes / 0=Exit): ') == 1:
                if x == 1: Member_menu()
                else: Administrator_menu()
            return

def View_books(x):
    print("\nBooks List:")
    print("ISBN  | Title      | Price  | Author    | Qty")
    print("-"*50)
    for k, info in bookslist['books'].items():
        print(f"{k:<5}| {info['Book title']:<10}| {info['Book price']:<7}| {info['Author']:<9}| {info['Quantity']}")
    if get_exit('Main menu? (1=Yes / 0=Exit): ') == 1:
        if x == 1: Member_menu()
        else: Administrator_menu()

# ---------- Member Functions ----------
def Add_member(x):
    global Member_ID, Administrator_ID
    while True:
        if x == 1:
            print("\nRegistering new member")
            name = get_text("Name: ")
            age = get_positive_int("Age: ")
            career = get_text("Career: ")
            phone = get_positive_int("Phone: ")
            bookslist['members'][str(Member_ID)] = {'ID': Member_ID,'Name': name,'Age': age,'Career': career,'Number': phone}
            print(f"Member registered with ID {Member_ID}")
            Member_ID += 1
        else:
            print("\nAdding Administrator")
            name = get_text("Name: ")
            age = get_positive_int("Age: ")
            position = get_text("Position: ")
            phone = get_positive_int("Phone: ")
            bookslist['Administrator'][str(Administrator_ID)] = {'Name': name,'Age': age,'Position': position,'Number': phone}
            print(f"Administrator registered with ID {Administrator_ID}")
            Administrator_ID += 1
        save_data()
        if get_exit('Add another member? (1=Yes / 0=No): ') == 0:
            if get_exit('Main menu? (1=Yes / 0=Exit): ') == 1:
                if x == 1: Member_menu()
                else: Administrator_menu()
            return

def View_users(x):
    print("\nUsers List:")
    if x == 1:
        print("ID | Name   | Age | Career | Phone")
        print("-"*40)
        for k,v in bookslist['members'].items():
            print(f"{k:<3}| {v['Name']:<6}| {v['Age']:<3}| {v['Career']:<6}| {v['Number']}")
        if get_exit('Main menu? (1=Yes / 0=Exit): ') == 1: Member_menu()
    else:
        while True:
            ans = get_positive_int('1.Normal members 2.Administrators: ')
            if ans == 1:
                print("ID | Name   | Age | Career | Phone")
                for k,v in bookslist['members'].items():
                    print(f"{k:<3}| {v['Name']:<6}| {v['Age']:<3}| {v['Career']:<6}| {v['Number']}")
            else:
                print("ID | Name   | Age | Position | Phone")
                for k,v in bookslist['Administrator'].items():
                    print(f"{k:<3}| {v['Name']:<6}| {v['Age']:<3}| {v['Position']:<8}| {v['Number']}")
            if get_exit('Main menu? (1=Yes / 0=Exit): ') == 1: Administrator_menu(); return

def Remove_member(x):
    while True:
        if x == 1:
            print("\nNormal Members:")
            for k,v in bookslist['members'].items():
                print(f"{k}: {v['Name']} | {v['Career']} | {v['Number']}")
            mid = get_positive_int('Enter Member ID to delete: ')
            if not Available(mid,'members'): print('Invalid'); continue
            del bookslist['members'][str(mid)]
            print('Member deleted')
            save_data()
            if get_exit('Main menu? (1=Yes / 0=Exit): ') == 1: Member_menu(); return
        else:
            ans = get_positive_int('1.Normal 2.Administrator: ')
            if ans == 1: dict_type = 'members'
            else: dict_type = 'Administrator'
            for k,v in bookslist[dict_type].items():
                print(f"{k}: {v['Name']} | {v.get('Career',v.get('Position'))} | {v['Number']}")
            mid = get_positive_int('Enter ID to delete: ')
            if not Available(mid,dict_type): print('Invalid'); continue
            del bookslist[dict_type][str(mid)]
            print(f"{dict_type[:-1]} deleted")
            save_data()
            if get_exit('Main menu? (1=Yes / 0=Exit): ') == 1: Administrator_menu(); return

# ---------- Book Issue / Return ----------
def Book_issue(x):
    while True:
        uid = get_positive_int('Enter user ID: ')
        if not Available(uid,'members'): print('Member not registered'); continue
        if str(uid) in toreturn:
            print(f"Return book '{toreturn[str(uid)]}' first")
            if x==1: Member_menu(); return
            else: Administrator_menu(); return
        break
    View_books(x)
    bid = get_positive_int('Enter ISBN to borrow: ')
    if not Available(bid,'books') or bookslist['books'][str(bid)]['Quantity']==0:
        print('Book unavailable'); return
    toreturn[str(uid)] = bookslist['books'][str(bid)]['Book title']
    bookslist['books'][str(bid)]['Quantity'] -= 1
    d = date.today(); r = d + timedelta(days=7)
    print(f"Issued '{toreturn[str(uid)]}' | Date:{d} | Return by:{r}")
    save_data()
    if get_exit('Main menu? (1=Yes / 0=Exit): ') == 1:
        if x==1: Member_menu()
        else: Administrator_menu()

def Book_return(x):
  while True:
    bid = get_positive_int('Enter ISBN to return: ')
    uid = get_positive_int('Enter User ID: ')
    if not Available(bid,'books') or not Available(uid,'members'):
        print('Invalid');continue
    bookslist['books'][str(bid)]['Quantity'] += 1
    if str(uid) in toreturn: del toreturn[str(uid)]
    print('Book returned successfully')
    save_data()
    if get_exit('Main menu? (1=Yes / 0=Exit): ') == 1:
        if x==1: Member_menu()
        else: Administrator_menu()

# ---------- Save / Load ----------
def save_data():
    data = {
        "bookslist": bookslist,
        "toreturn": toreturn,
        "Book_ID": Book_ID,
        "Member_ID": Member_ID,
        "Administrator_ID": Administrator_ID
    }
    with open("data/library_data.json", "w") as f:
        json.dump(data,f,indent=4)
    print("Data saved successfully")

def load_data():
    global bookslist, toreturn, Book_ID, Member_ID, Administrator_ID
    try:
        with open("data/library_data.json", "r") as f:
            data = json.load(f)
        bookslist = data.get("bookslist", bookslist)
        toreturn = data.get("toreturn", toreturn)
        Book_ID = data.get("Book_ID", Book_ID)
        Member_ID = data.get("Member_ID", Member_ID)
        Administrator_ID = data.get("Administrator_ID", Administrator_ID)
        print("Data loaded successfully")
    except:
        print("No saved data found")

# ---------- Start Program ----------
load_data()
Menu()
