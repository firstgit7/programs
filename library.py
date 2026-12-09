

class Book():
    def __init__(self,bid,title,author,total):
        self.bid=bid
        self.title=title
        self.author=author
        self.total=total
        self.available_copies=total

class Member():
    def __init__(self,mid,name):
        self.mid=mid
        self.name=name
  
       
class Transaction():
    def __init__(self,id,mid,bid,status):
        self.id=id
        self.mid=mid
        self.bid=bid
        self.status=status




class Libraryservice():
    def __init__(self):
        self.books={}
        self.members={}
        self.borrow={}
        self.counters={"B":1,"M":1,"BR":1}

    def gen_id(self,string):
        id =f"{string}{self.counters[string]}"
        self.counters[string]+=1
        return id
    def add_member(self,name):
        id=self.gen_id("M")
        member=Member(id,name)
        self.members[id]=member
        return f"User with Id-{id} created successfully"

    def add_bbok(self,title,author,total):
        id=self.gen_id("B")
        book=Book(id,title,author,total)
        self.books[id]=book
        return f"Book added with ID {id} successfully"

    def borrow_book(self,bid,mid):
        id=self.gen_id("BR")
        if self.books[bid].available_copies==0:
            raise ValueError(f"the Book with id {bid} is OUT OF STOCK")
        b=Transaction(id,mid,bid,"BORROWED")
        self.books[bid].available_copies-=1
        self.borrow[id]=b
        return f"Book {bid} borrowed by {mid} successfull"


    def return_book(self,bid,mid):
       
            if bid not in self.borrow:
                raise KeyError(f"Book not found ")
            if mid not in self.borrow:
                raise PermissionError(f"User not found ")
            
            
            self.books[bid].available_copies+=1
            self.borrow[bid]["status"]="RETURNED"
            return f"Book {bid} RETURN  by {mid} successfull"
    

def run():
    while True:

        print("============================\n SELECT OPTIONS \n ======================")
        inn=input("enter : option no")
        if inn==0:



















from enum import Enum


# ==========================================
# 1. ENUMS & MODELS
# ==========================================
class BorrowStatus(Enum):
    BORROWED = "BORROWED"
    RETURNED = "RETURNED"


class Book:
    def __init__(self, bid: str, title: str, author: str, total_copies: int):
        self.id = bid
        self.title = title
        self.author = author
        self.total_copies = total_copies
        self.available_copies = total_copies


class Member:
    def __init__(self, mid: str, name: str):
        self.id = mid
        self.name = name


class BorrowRecord:
    def __init__(self, record_id: str, member_id: str, book_id: str):
        self.id = record_id
        self.member_id = member_id
        self.book_id = book_id
        self.status = BorrowStatus.BORROWED


# ==========================================
# 2. SERVICE LAYER (All Business Rules)
# ==========================================
class LibraryService:
    MAX_BORROW_LIMIT = 3

    def __init__(self):
        self.books: dict[str, Book] = {}
        self.members: dict[str, Member] = {}
        self.records: dict[str, BorrowRecord] = {}
        self._counters = {"B": 1, "M": 1, "BR": 1}

    def _gen_id(self, prefix: str) -> str:
        uid = f"{prefix}{self._counters[prefix]}"
        self._counters[prefix] += 1
        return uid

    # Req 1: Register books
    def add_book(self, title: str, author: str, total_copies: int) -> Book:
        if total_copies <= 0:
            raise ValueError("Total copies must be at least 1.")
        bid = self._gen_id("B")
        book = Book(bid, title, author, total_copies)
        self.books[bid] = book  # Must save to dictionary!
        return book

    # Req 2: Register members
    def register_member(self, name: str) -> Member:
        mid = self._gen_id("M")
        member = Member(mid, name)
        self.members[mid] = member  # Must save to dictionary!
        return member

    # Req 3: Display all books
    def get_all_books(self) -> list[Book]:
        return list(self.books.values())

    # Req 4, 5, 6 & Rules: Borrow a book
    def borrow_book(self, mid: str, bid: str) -> BorrowRecord:
        # Step A: Validate IDs exist
        if mid not in self.members:
            raise KeyError(f"Member ID '{mid}' does not exist.")
        if bid not in self.books:
            raise KeyError(f"Book ID '{bid}' does not exist.")

        book = self.books[bid]

        # Step B: Check stock availability
        if book.available_copies <= 0:
            raise ValueError(f"Book '{book.title}' ({bid}) is out of stock.")

        # Step C: Check active borrows for this member
        active_member_records = [
            r for r in self.records.values()
            if r.member_id == mid and r.status == BorrowStatus.BORROWED
        ]

        # Rule: Max 3 active books per member
        if len(active_member_records) >= self.MAX_BORROW_LIMIT:
            raise ValueError(f"Member '{mid}' already holds {self.MAX_BORROW_LIMIT} active books.")

        # Rule: Cannot borrow the same book twice simultaneously
        if any(r.book_id == bid for r in active_member_records):
            raise ValueError(f"Member '{mid}' already has an active copy of book '{bid}'.")

        # Step D: Generate ID & update state only after all checks pass
        record_id = self._gen_id("BR")
        record = BorrowRecord(record_id, mid, bid)
        book.available_copies -= 1
        self.records[record_id] = record
        return record

    # Req 7 & Rules: Return a book
    def return_book(self, mid: str, record_id: str) -> BorrowRecord:
        if mid not in self.members:
            raise KeyError(f"Member ID '{mid}' does not exist.")
        if record_id not in self.records:
            raise KeyError(f"Borrow Record '{record_id}' does not exist.")

        record = self.records[record_id]

        # Rule: Ownership check
        if record.member_id != mid:
            raise PermissionError(f"Member '{mid}' cannot return record '{record_id}' borrowed by another member.")

        # Rule: Cannot return an already returned book
        if record.status == BorrowStatus.RETURNED:
            raise ValueError(f"Record '{record_id}' is already marked as RETURNED.")

        # Update state
        record.status = BorrowStatus.RETURNED
        self.books[record.book_id].available_copies += 1
        return record

    # Req 8: Member views their borrow history
    def get_member_history(self, mid: str) -> list[BorrowRecord]:
        if mid not in self.members:
            raise KeyError(f"Member ID '{mid}' does not exist.")
        return [r for r in self.records.values() if r.member_id == mid]

    # Req 9: Librarian views all currently borrowed books
    def get_all_active_borrows(self) -> list[BorrowRecord]:
        return [r for r in self.records.values() if r.status == BorrowStatus.BORROWED]


# ==========================================
# 3. CONSOLE INTERFACE (Driver)
# ==========================================
def run():
    lib = LibraryService()

    while True:
        print("\n=== LIBRARY LENDING SYSTEM ===")
        print("1. Add Book            2. Register Member    3. View All Books")
        print("4. Borrow Book         5. Return Book        6. Member History")
        print("7. Active Borrows (Admin)                    0. Exit")

        choice = input("\nSelect option: ").strip()

        try:
            if choice == "1":
                title = input("Title: ").strip()
                author = input("Author: ").strip()
                copies = int(input("Total Copies: ").strip())
                book = lib.add_book(title, author, copies)
                print(f"Book added: {book.id} | '{book.title}' ({book.available_copies} copies)")

            elif choice == "2":
                name = input("Member Name: ").strip()
                member = lib.register_member(name)
                print(f"Member registered: {member.id} | {member.name}")

            elif choice == "3":
                books = lib.get_all_books()
                if not books:
                    print("No books in library.")
                for b in books:
                    print(f"  {b.id} | '{b.title}' by {b.author} | Available: {b.available_copies}/{b.total_copies}")

            elif choice == "4":
                mid = input("Member ID (e.g., M1): ").strip().upper()
                bid = input("Book ID (e.g., B1): ").strip().upper()
                rec = lib.borrow_book(mid, bid)
                print(f"Borrowed! Record ID: {rec.id} | Member: {rec.member_id} | Book: {rec.book_id}")

            elif choice == "5":
                mid = input("Member ID (e.g., M1): ").strip().upper()
                rec_id = input("Borrow Record ID (e.g., BR1): ").strip().upper()
                rec = lib.return_book(mid, rec_id)
                print(f"Returned! Record {rec.id} closed. Book {rec.book_id} stock restored.")

            elif choice == "6":
                mid = input("Member ID (e.g., M1): ").strip().upper()
                history = lib.get_member_history(mid)
                if not history:
                    print("No borrow history.")
                for r in history:
                    book_title = lib.books[r.book_id].title
                    print(f"  {r.id} | Book: '{book_title}' ({r.book_id}) | Status: {r.status.value}")

            elif choice == "7":
                active = lib.get_all_active_borrows()
                if not active:
                    print("No active borrows right now.")
                for r in active:
                    m_name = lib.members[r.member_id].name
                    b_title = lib.books[r.book_id].title
                    print(f"  {r.id} | '{b_title}' ({r.book_id}) -> Held by {m_name} ({r.member_id})")

            elif choice == "0":
                print("Goodbye!")
                break

            else:
                print("Invalid choice.")

        except (KeyError, ValueError, PermissionError) as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    run()










# ==========================================
# 1. IN-MEMORY DATA STORAGE
# ==========================================
books = {}     # { "B1": {"id": "B1", "title": "...", "author": "...", "total_copies": 3, "available_copies": 3} }
members = {}   # { "M1": {"id": "M1", "name": "..."} }
records = {}   # { "BR1": {"id": "BR1", "member_id": "M1", "book_id": "B1", "status": "BORROWED"} }

counters = {"B": 1, "M": 1, "BR": 1}
MAX_BORROW_LIMIT = 3


def gen_id(prefix):
    uid = f"{prefix}{counters[prefix]}"
    counters[prefix] += 1
    return uid


# ==========================================
# 2. CORE BUSINESS LOGIC FUNCTIONS
# ==========================================

# Req 1: Register books
def add_book(title, author, total_copies):
    if total_copies <= 0:
        raise ValueError("Total copies must be at least 1.")

    bid = gen_id("B")
    book = {
        "id": bid,
        "title": title,
        "author": author,
        "total_copies": total_copies,
        "available_copies": total_copies,
    }
    books[bid] = book
    return book


# Req 2: Register members
def register_member(name):
    mid = gen_id("M")
    member = {
        "id": mid,
        "name": name,
    }
    members[mid] = member
    return member


# Req 3: Display all books
def get_all_books():
    return list(books.values())


# Req 4, 5, 6 & Rules: Borrow a book
def borrow_book(mid, bid):
    # Step A: Validate IDs exist
    if mid not in members:
        raise KeyError(f"Member ID '{mid}' does not exist.")
    if bid not in books:
        raise KeyError(f"Book ID '{bid}' does not exist.")

    book = books[bid]

    # Step B: Check stock availability
    if book["available_copies"] <= 0:
        raise ValueError(f"Book '{book['title']}' ({bid}) is out of stock.")

    # Step C: Check active borrows for this member
    active_member_records = [
        r for r in records.values()
        if r["member_id"] == mid and r["status"] == "BORROWED"
    ]

    # Rule: Max 3 active books per member
    if len(active_member_records) >= MAX_BORROW_LIMIT:
        raise ValueError(f"Member '{mid}' already holds {MAX_BORROW_LIMIT} active books.")

    # Rule: Cannot borrow the same book twice simultaneously
    if any(r["book_id"] == bid for r in active_member_records):
        raise ValueError(f"Member '{mid}' already has an active copy of book '{bid}'.")

    # Step D: Generate ID & update state after all checks pass
    record_id = gen_id("BR")
    record = {
        "id": record_id,
        "member_id": mid,
        "book_id": bid,
        "status": "BORROWED",
    }
    book["available_copies"] -= 1
    records[record_id] = record
    return record


# Req 7 & Rules: Return a book
def return_book(mid, record_id):
    if mid not in members:
        raise KeyError(f"Member ID '{mid}' does not exist.")
    if record_id not in records:
        raise KeyError(f"Borrow Record '{record_id}' does not exist.")

    record = records[record_id]

    # Rule: Ownership check
    if record["member_id"] != mid:
        raise PermissionError(f"Member '{mid}' cannot return record '{record_id}' borrowed by another member.")

    # Rule: Cannot return an already returned book
    if record["status"] == "RETURNED":
        raise ValueError(f"Record '{record_id}' is already marked as RETURNED.")

    # Update state
    record["status"] = "RETURNED"
    books[record["book_id"]]["available_copies"] += 1
    return record


# Req 8: Member views their borrow history
def get_member_history(mid):
    if mid not in members:
        raise KeyError(f"Member ID '{mid}' does not exist.")
    return [r for r in records.values() if r["member_id"] == mid]


# Req 9: Librarian views all currently borrowed books
def get_all_active_borrows():
    return [r for r in records.values() if r["status"] == "BORROWED"]


# ==========================================
# 3. CONSOLE INTERFACE (Driver)
# ==========================================
def run():
    while True:
        print("\n=== LIBRARY LENDING SYSTEM (DICT VERSION) ===")
        print("1. Add Book            2. Register Member    3. View All Books")
        print("4. Borrow Book         5. Return Book        6. Member History")
        print("7. Active Borrows (Admin)                    0. Exit")

        choice = input("\nSelect option: ").strip()

        try:
            if choice == "1":
                title = input("Title: ").strip()
                author = input("Author: ").strip()
                copies = int(input("Total Copies: ").strip())
                book = add_book(title, author, copies)
                print(f"Book added: {book['id']} | '{book['title']}' ({book['available_copies']} copies)")

            elif choice == "2":
                name = input("Member Name: ").strip()
                member = register_member(name)
                print(f"Member registered: {member['id']} | {member['name']}")

            elif choice == "3":
                all_books = get_all_books()
                if not all_books:
                    print("No books in library.")
                for b in all_books:
                    print(f"  {b['id']} | '{b['title']}' by {b['author']} | Available: {b['available_copies']}/{b['total_copies']}")

            elif choice == "4":
                mid = input("Member ID (e.g., M1): ").strip().upper()
                bid = input("Book ID (e.g., B1): ").strip().upper()
                rec = borrow_book(mid, bid)
                print(f"Borrowed! Record ID: {rec['id']} | Member: {rec['member_id']} | Book: {rec['book_id']}")

            elif choice == "5":
                mid = input("Member ID (e.g., M1): ").strip().upper()
                rec_id = input("Borrow Record ID (e.g., BR1): ").strip().upper()
                rec = return_book(mid, rec_id)
                print(f"Returned! Record {rec['id']} closed. Book {rec['book_id']} stock restored.")

            elif choice == "6":
                mid = input("Member ID (e.g., M1): ").strip().upper()
                history = get_member_history(mid)
                if not history:
                    print("No borrow history.")
                for r in history:
                    book_title = books[r["book_id"]]["title"]
                    print(f"  {r['id']} | Book: '{book_title}' ({r['book_id']}) | Status: {r['status']}")

            elif choice == "7":
                active = get_all_active_borrows()
                if not active:
                    print("No active borrows right now.")
                for r in active:
                    m_name = members[r["member_id"]]["name"]
                    b_title = books[r["book_id"]]["title"]
                    print(f"  {r['id']} | '{b_title}' ({r['book_id']}) -> Held by {m_name} ({r['member_id']})")

            elif choice == "0":
                print("Goodbye!")
                break

            else:
                print("Invalid choice.")

        except (KeyError, ValueError, PermissionError) as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    run()