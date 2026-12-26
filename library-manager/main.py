
# main.py

from models import Book, Magazine, DVD, Member, LibraryItem


# 1. Create library items
book = Book("Python 101", 1, "A. Rao")

magazine = Magazine("Science Today", 2, 15)

dvd = DVD("Learning Python", 3, 120)


# 2. Create two members
alice = Member("Alice", 101)

bob = Member("Bob", 102, max_items=1)


print("========== LIBRARY MANAGEMENT SYSTEM ==========\n")


# 3. Borrowing items
print("1. BORROWING ITEMS")

try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())

    bob.borrow(book)

except ValueError as e:
    print("Could not borrow:", e)


# 4. Try borrowing the same item twice
print("\n2. BORROWING THE SAME ITEM TWICE")

try:
    alice.borrow(book)

except ValueError as e:
    print("Error:", e)


# 5. Borrowing limit demonstration
print("\n3. BORROWING LIMIT")

try:
    bob.borrow(magazine)
    print("Bob borrowed:", magazine.describe())

    bob.borrow(dvd)

except ValueError as e:
    print("Error:", e)


# 6. Returning an item not borrowed
print("\n4. RETURNING AN UNBORROWED ITEM")

try:
    bob.return_item(book)

except ValueError as e:
    print("Error:", e)


# 7. Polymorphism: Late fee calculation
print("\n5. LATE FEE CALCULATION")

items = [book, magazine, dvd]

for item in items:
    print(
        item.describe(),
        "-> Late fee for 3 days: Rs",
        item.late_fee(3)
    )


# 8. Returning borrowed items
print("\n6. RETURNING ITEMS")

try:
    fee = alice.return_item(book, 3)
    print("Alice returned:", book.title)
    print("Late fee: Rs", fee)

    fee = bob.return_item(magazine, 3)
    print("Bob returned:", magazine.title)
    print("Late fee: Rs", fee)

except ValueError as e:
    print("Error:", e)


# 9. Encapsulation demonstration
print("\n7. ENCAPSULATION")

try:
    print(book.__available)

except AttributeError:
    print("Cannot access __available directly (private attribute).")

print("Availability using method:", book.is_available())


# 10. Borrowed items list
print("\n8. MEMBER BORROWED ITEMS")

print("Alice's borrowed items:", alice.borrowed_titles())
print("Bob's borrowed items:", bob.borrowed_titles())


# 11. Class attribute demonstration
print("\n9. TOTAL LIBRARY ITEMS")

print("Total items created:", LibraryItem.total_items)


print("\n========== PROGRAM COMPLETED ==========")
