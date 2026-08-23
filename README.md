# Library Management System

A console-based Library Management System built in Python using object-oriented programming. It models a small library where books can be catalogued, members can register, and books can be borrowed and returned — with data persisted to disk between sessions.

## Features

- **Book management** — add and remove books, each identified by a unique ISBN
- **Member management** — register new members, look up existing members by name or ID
- **Borrowing** — check availability, borrow a book, and automatically add it to the member's borrowed list
- **Returning** — return a book, update its availability, and remove it from the member's list
- **Search** — find books by title, author, or ISBN
- **Reporting** — list all currently available books and all currently borrowed books
- **Persistence** — library state is saved to `library.json` and automatically reloaded when the program starts
- **Type hints** — uses Python type annotations for better readability and maintainability
- **Input validation** — handles invalid menu inputs and basic user errors

## Design

The system is built around three classes:

| Class | Responsibility |
|---|---|
| `Book` | Holds `title`, `author`, `isbn`, and `is_available` status |
| `Member` | Holds `name`, `member_id`, and their `borrowed_books` list |
| `Library` | Manages books and members, borrowing/returning, searching, and data persistence |

The project uses object-oriented design to separate responsibilities between books, members, and the library.

## Getting Started

### Requirements

- Python 3.10+
- Pytest (for running tests)

The project uses `match/case` and the `X | None` type-hint syntax.

### Run the Application

Clone the repository:

```bash
git clone https://github.com/Dhirajsingh77/library-management-system.git
cd library-management-system
