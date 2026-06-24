from book import Book
from student import Student

class Library:
    def __init__(self):
        self.books = {}    
        self.students = {}  

    def add_book(self, book_id: str, title: str, author: str, quantity: int):
        if book_id in self.books:
            self.books[book_id].quantity += quantity
        else:
            self.books[book_id] = Book(book_id, title, author, quantity)
        print("-> Thêm sách thành công!")

    def view_books(self):
        if not self.books:
            print("Thư viện hiện chưa có sách.")
            return
        print("\n--- DANH SÁCH SÁCH ---")
        for book in self.books.values():
            book.show_info()

    def search_book(self, book_id: str):
        if book_id in self.books:
            print("-> Đã tìm thấy sách:")
            self.books[book_id].show_info()
            return self.books[book_id]
        else:
            print("-> Book not found (Mã sách không tồn tại)!")
            return None

    def delete_book(self, book_id: str):
        if book_id in self.books:
            del self.books[book_id]
            print(f"-> Đã xóa sách có mã {book_id} thành công!")
        else:
            print("-> Book not found (Không thể xóa vì không tồn tại)!")

    def add_student(self, student_id: str, name: str, class_name: str):
        if student_id in self.students:
            print("-> Mã sinh viên đã tồn tại!")
        else:
            self.students[student_id] = Student(student_id, name, class_name)
            print("-> Thêm sinh viên thành công!")

    def view_students(self):
        if not self.students:
            print("Chưa có sinh viên nào trong hệ thống.")
            return
        print("\n--- DANH SÁCH SINH VIÊN ---")
        for student in self.students.values():
            student.show_info()

    def search_student(self, student_id: str):
        if student_id in self.students:
            print("-> Đã tìm thấy sinh viên:")
            self.students[student_id].show_info()
            return self.students[student_id]
        else:
            print("-> Student not found (Mã sinh viên không tồn tại)!")
            return None

    def delete_student(self, student_id: str):
        if student_id in self.students:
            del self.students[student_id]
            print(f"-> Đã xóa sinh viên có mã {student_id} thành công!")
        else:
            print("-> Student not found (Không thể xóa vì không tồn tại)!")

    def borrow_book(self, student_id: str, book_id: str):
        if student_id not in self.students:
            print("-> Student not found!")
            return
        
        if book_id not in self.books:
            print("-> Book not found!")
            return

        book = self.books[book_id]
        if book.quantity > 0:
            book.quantity -= 1  
            print(f"-> Sinh viên {self.students[student_id].name} mượn thành công cuốn '{book.title}'!")
        else:
            print("-> Sách này hiện đã hết số lượng để mượn!")

    def return_book(self, student_id: str, book_id: str):
        if student_id not in self.students:
            print("-> Student not found!")
            return
        if book_id not in self.books:
            print("-> Book not found!")
            return

        book = self.books[book_id]
        book.quantity += 1  
        print(f"-> Sinh viên {self.students[student_id].name} trả thành công cuốn '{book.title}'!")