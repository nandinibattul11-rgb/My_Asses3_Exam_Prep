class Book:
    def __init__(self, title, author, available):
        self.title = title
        self.author = author
        self.available = available

    def borrow_book(self):
        try:
            if self.available:
                self.available = False
                print("Book Borrowed Successfully")
            else:
                raise ValueError("Book is Not Available!")

        except ValueError as e:
            print("Error:", e)

    def return_book(self):
        self.available = True
        print("Book Returned Successfully")

    def display_details(self):
        print("Book Details")
        print("Title:", self.title)
        print("Author:", self.author)
        print("Available:", self.available)


b1 = Book("Python Basics", "John", True)

b1.display_details()

b1.borrow_book()

b1.display_details()

b1.return_book()

b1.display_details()