'''
=====================================================================
QUESTION 5: LIBRARY BOOK RECORDS
================================

A library maintains book information using NamedTuple.

Fields:
book_id, title, author, price

Requirements:

1. Read N book records from the user and store them in a list of NamedTuples.
2. Display all book details.
3. Find and display the most expensive book.
4. Search books by author name.
5. Calculate and display the average price of all books.

=====================================================================
'''

from collections import namedtuple

Book = namedtuple("Book",
                  ["book_id", "title", "author", "price"])

n = int(input("Enter number of books: "))

books = []

for i in range(n):
    print("\nEnter details of Book", i + 1)

    book_id = input("Enter Book ID: ")
    title = input("Enter Title: ")
    author = input("Enter Author: ")
    price = int(input("Enter Price: "))

    books.append(
        Book(book_id,
             title,
             author,
             price)
    )

# Display all book details
print("\nAll Book Details:")
for i in books:
    print(i.book_id,
          i.title,
          i.author,
          i.price)

# Most expensive book
highest = books[0]

for i in books:
    if i.price > highest.price:
        highest = i

print("\nMost Expensive Book:")
print(highest.book_id,
      highest.title,
      highest.author,
      highest.price)

# Average book price
total = 0

for i in books:
    total += i.price

average = total / len(books)

print("\nAverage Book Price:")
print(average)

# Search books by author
author_name = input("\nEnter Author Name: ")

print("\nBooks Written By", author_name + ":")

found = False

for i in books:
    if i.author.lower() == author_name.lower():
        print(i.book_id,
              i.title,
              i.author,
              i.price)
        found = True

if found == False:
    print("No books found by this author.")