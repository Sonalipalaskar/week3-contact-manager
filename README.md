Contact Management System
=====================================================================================================================================

A simple yet powerful Contact Management System built using Python.
This application allows users to store, manage, search, update, and delete contacts efficiently using dictionaries and file handling.

 Features
=====================================================================================================================================

 Add new contacts

 Search contacts (partial name matching)

 Update existing contacts

 Delete contacts with confirmation

 View all contacts

 View contact statistics

 Export contacts to CSV

 Data persistence using JSON

 Input validation (Name, Phone, Group)

 Unit testing support

Technologies Used
====================================================================================================================================

Python 3.x

JSON (for data storage)

CSV (for export functionality)

unittest (for testing)

Regular Expressions (for validation)

 Project Structure
=====================================================================================================================================
week3-contact-manager/
│── contacts_manager.py
│── contacts_data.json
│── contacts_export.csv
│── test_contacts.py
│── README.md
│── requirements.txt
└── .gitignore

 Contact Data Structure
=====================================================================================================================================

Contacts are stored using a dictionary format:

{
    "John Doe": {
        "phone": "9876543210",
        "email": "john@example.com",
        "address": "123 Main Street",
        "group": "Friends",
        "last_updated": "2026-02-16T10:45:00"
    }
}

▶ How to Run the Application
=====================================================================================================================================

Make sure Python 3 is installed.

Navigate to the project folder.

Run the following command:

python contacts_manager.py

How to Run Tests
=====================================================================================================================================

To run unit tests:

python test_contacts.py


Expected Output:

..........
----------------------------------------------------------------------
Ran 10 tests

OK

Input Validations Implemented
=====================================================================================================================================

✔ Name must contain only alphabets and spaces

✔ Phone number must contain exactly 10 digits

✔ Group must be one of the predefined categories:

Friends

Work

Family

Other

 Statistics Feature
=====================================================================================================================================

The system displays:

Total number of contacts

Contacts grouped by category

Recently updated contacts (last 7 days)

 Export Feature

Contacts can be exported to:

contacts_export.csv


This file can be opened in Excel or Google Sheets.

⚠ Error Handling
=====================================================================================================================================

The system handles:

Invalid menu choices

Duplicate contact names

Invalid phone numbers

Invalid group names

Updating/deleting non-existing contacts

Missing data file

 Testing Coverage
=====================================================================================================================================

Unit tests cover:

Name validation

Phone validation

Group validation

Basic contact dictionary structure

 Learning Outcomes
=====================================================================================================================================

Through this project, you will understand:

Dictionary-based data storage

CRUD operations in Python

File handling using JSON

Data validation using regex

Menu-driven program design

Unit testing with unittest

Modular function design


Contact Management System
=====================================================================================================================================

Managing contacts should be simple, organized, and stress-free.
This project is a clean, menu-driven Contact Management System built using Python that allows users to store and manage contact details efficiently.

Instead of saving numbers randomly, this system helps you organize contacts properly with validation, grouping, search functionality, and persistent storage.

What This Project Can Do
=====================================================================================================================================

With this application, you can:

 Add new contacts

 Search contacts using partial names

 Update existing contact details

 Delete contacts safely with confirmation

 View all saved contacts

 Check useful statistics (like total contacts and group distribution)

 Export your contacts to a CSV file

 Automatically save your data using JSON

Everything runs in a clean, easy-to-use menu system inside the terminal.

Behind the Scenes
=====================================================================================================================================

This project is built using:

Python 3

Dictionaries for storing contact data

JSON for saving data permanently

CSV for exporting contacts

Regular Expressions (Regex) for validation

unittest for testing

No external libraries are required.

📂 Project Structure
week3-contact-manager/
│── contacts_manager.py
│── contacts_data.json
│── contacts_export.csv
│── test_contacts.py
│── README.md
│── requirements.txt
└── .gitignore

 How Contacts Are Stored

 ====================================================================================================================================

Each contact is stored in a dictionary format like this:

{
    "John Doe": {
        "phone": "9876543210",
        "email": "john@example.com",
        "address": "123 Main Street",
        "group": "Friends",
        "last_updated": "2026-02-16T10:45:00"
    }
}


This structure makes it easy to manage, update, and search contacts efficiently.

▶ How to Run the Program

Make sure Python 3 is installed on your system.

Open your terminal in the project folder.

Run:

python contacts_manager.py


You’ll see the main menu and can start managing contacts right away.

Running Tests
=====================================================================================================================================

To check if everything is working correctly, run:

python test_contacts.py


If all tests pass, you’ll see:

Ran X tests
OK


This confirms that your validation logic and core functions are working properly.

Built-In Validations
=====================================================================================================================================

To keep your data clean and accurate:

Names must contain only alphabets and spaces

Phone numbers must contain exactly 10 digits

Groups must be one of:

Friends

Work

Family

Other

If incorrect data is entered, the system gives clear feedback and prevents errors.

 Statistics Feature
====================================================================================================================================

The system gives you quick insights like:

Total number of contacts

Contacts categorized by group

Contacts updated within the last 7 days

This makes it more than just a storage tool — it becomes a small management system.

Exporting Contacts
=====================================================================================================================================

You can export all contacts into:

contacts_export.csv


This file can be opened easily in Excel or Google Sheets for further use.

 What You Learn From This Project
=====================================================================================================================================

While building this system, you practice:

Dictionary-based data handling

CRUD operations in Python

File handling with JSON

Data validation using regex

Writing modular and reusable functions

Creating menu-driven applications

Writing unit tests

It’s a great hands-on project for strengthening Python fundamentals.

Final Note
=====================================================================================================================================

This project was built as a practical exercise to strengthen core Python concepts while solving a real-world problem in a structured way.

Simple idea. Clean logic. Practical implementation.