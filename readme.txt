# Library Management System (CLI)

A **Command-Line Interface Library Management System** built in Python.  
This system allows managing books, members, and administrators, including book issue and return, with persistent storage using JSON.

---

## Features

- **Book Management**
  - Add, update, delete, and view books
  - Track quantity and availability

- **Member Management**
  - Register normal members
  - Add and manage administrators
  - View and remove members

- **Book Issue & Return**
  - Borrow books with availability check
  - Return books and update stock
  - Tracks due dates (7-day borrow period)

- **Persistent Data**
  - All data stored in `library_data.json`
  - Auto-loads data on program start

- **User-Friendly CLI**
  - Separate menus for members and administrators
  - Input validation for smooth operation
