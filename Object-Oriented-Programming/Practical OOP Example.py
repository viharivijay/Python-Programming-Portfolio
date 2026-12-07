
# Practical OOP Example: Library Management System

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_available = True

    def borrow_book(self):
        if self.is_available:
            self.is_available = False
            print(self.title, "borrowed successfully")
        else:
            print(self.title, "is currently unavailable")

    def return_book(self):
        self.is_available = True
        print(self.title, "returned successfully")

    def display_details(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Available:", self.is_available)


book1 = Book("Python Programming", "John Smith")

book1.display_details()
book1.borrow_book()
book1.display_details()
book1.return_book()
