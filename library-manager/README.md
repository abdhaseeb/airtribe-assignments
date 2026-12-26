# Campus Library Management System

## Project Description

This project is a simple Library Management System developed using Python and Object-Oriented Programming(OOP) concepts.

It manages three types of library items: Books, Magazines and DVDs. Members can borrow and return items, and the system calculates late fees based on the item type. It also handles invalid operations using exceptions.

## Features

- Abstract parent class `LibraryItem`.
- Inheritance using `Book`, `Magazine` and `DVD`.
- Polymorphism through the `late_fee()` method.
- Encapsulation using private attributes.
- Borrowing and returning library items.
- Exception handling using `ValueError`.
- Class attribute to track the total number of items.

## Reflection Questions

### 1. Why is LibraryItem abstract, and what happens if DVD forgets to write late_fee()?

`LibraryItem` is abstract because it provides common properties and methods for all library items while requiring each child class to implement its own `late_fee()` method. If DVD does not implement `late_fee()`, it also remains abstract, and Python raises a `TypeError` when we try to create a DVD object.

### 2. What happens when you read item.__available from outside the class, and why do we use is_available() instead?

When we try to access `item.__available` outside the class, Python raises an `AttributeError` because the attribute is name-mangled to protect it from direct access. We use `is_available()` instead because it provides a controlled way to check the item's availability without directly accessing the private attribute.

### 3. What is the difference between LibraryItem.total_items and self.title?

`LibraryItem.total_items` is a class attribute shared by all objects of the LibraryItem class and its child classes. On the other hand, `self.title` is an instance attribute, meaning each library item object has its own title.

## How to Run

Run the following command:

```bash
python3 main.py
```