📚 Library Management Module
🧾 Overview

The Library Management module is a custom Odoo application that helps manage books, authors, rentals, and additional book services within a library.
It provides complete control for librarians and users to track book availability, rentals, and generate invoices for library-related services.

⚙️ Main Features

==> Books (library.book)

Store detailed information about each book (title, ISBN, cover, summary, authors, etc.).

Track available copies and rental counts dynamically.

Smart buttons to view active rentals.

==>Authors (library.author)

Manage author information, images, and biographies.

Automatically compute and view related books.

==> Rentals (library.rental)

Manage the renting process of books.

Ensure no book can be rented if there are no available copies.

Actions: Confirm Rental, Return Book, Mark as Lost.

==> Book Services (library.book.service)

Manage extra services offered to book borrowers (e.g., repair, wrapping, delivery, etc.).

Create invoices directly for services provided.

View related customer invoices.

🧾 Invoicing

Each Library Book Service can generate an invoice for the borrower using the “Create Invoice” button.

Created invoices are standard Customer Invoices (out_invoice) under Accounting → Customers → Invoices.

A smart button allows viewing all invoices related to the borrower.

🔐 Security & Access Control
User Groups

Library User

Can view their own rentals and services.

Cannot create or modify records.

Library Manager (Librarian)

Full control (create, edit, delete) over all library records.


🧠 Smart Buttons and Computations
Books:

is_available → Automatically calculated based on available copies.

num_available_copies → Computed as (total copies – rented/lost).

rental_count → Number of current rentals.

Smart Button: “View Rentals” → Shows all rented copies of the book.

Authors:

book_count → Counts all books linked to the author.

Smart Button: “View Books” → Opens related books.

Book Services:

invoce_count → Number of invoices linked to the borrower.

Smart Button: “View Invoices” → Shows related invoices.

Action: “Create Invoice” → Generates a customer invoice.

🧱 Dependencies

This module depends on the following Odoo core modules:

base

mail

contacts

product

account

📂 Module Structure
library_management/
├── models/
│   ├── library_book.py
│   ├── library_author.py
│   ├── library_rental.py
│   ├── library_book_service.py
│
├── security/
│   ├── ir.model.access.csv
│   ├──  group.xml
│
├── views/
│   ├── library_book_views.xml
│   ├── library_author_views.xml
│   ├── library_rental_views.xml
│   ├── library_book_service_views.xml
│
├── __init__.py
├── __manifest__.py
└── README.md

🚀 Usage

Navigate to Library → Books to manage books and authors.

Use Library → Rentals to rent out books and track returns.

Use Library → Book Services to record extra services and create invoices.

Managers can view all records, while users see only their related rentals and services.

👨‍💼 Author

Developed by: Mohammed Alaa
Compatible with: Odoo 18 Enterprise & Community