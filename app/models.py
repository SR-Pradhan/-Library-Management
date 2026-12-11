from datetime import date, timedelta


class Book:
    def __init__(self, book_id, title, author, is_available = True):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_available = is_available


class Members:
    def __init__(self, member_id, name, borrowed_books = None):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = borrowed_books if borrowed_books is not None else []

class Loan:
    def __init__(self, book_id, member_id, borrow_date):
        self.book_id = book_id
        self.member_id = member_id


        self.borrow_date = borrow_date if borrow_date is not None else date.today()
        self.due_date = self.borrow_date + timedelta(days=7)

        self.return_date = None

class BookNotAvailableError(Exception):
    pass








        