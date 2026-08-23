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


## Example Session

```
Select an option: 1
1. Add books from the library
2. Remove books from the library
select option :1
enter the title : Dune
enter the author  : Frank Herbert
enter the isbn : 9780441172719

Select an option: 2
1. Member already exist
2. Register new members
select option : 2
enter your name  : Alex
enter your member id  : 001
Name :Alex ,ID : 001 registered successfully

Select an option: 3
1. check availability
2. add to member's borrowed list
select option : 2
enter your name or member_id : Alex
enter the isbn of book 9780441172719
 Title :Dune is available
 borrowed successfully
```


### Run the Application

Clone the repository:

```bash
git clone https://github.com/Dhirajsingh77/library-management-system.git
cd library-management-system
