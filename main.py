from library import Library

def main():
    library = Library()

    library.add_book("B01", "Python Basic", "Nguyễn Văn A", 10)
    library.add_book("B02", "OOP Python", "Trần Văn B", 5)
    library.add_student("S01", "Lê Văn C", "CNTT1")

    while True:
        print("\n========== LIBRARY MANAGEMENT ==========")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Delete Book")
        print("5. Add Student")
        print("6. View Students")
        print("7. Search Student")
        print("8. Delete Student")
        print("9. Borrow Book")
        print("10. Return Book")
        print("0. Exit")
        print("========================================")
        
        choice = input("Nhập lựa chọn của bạn: ").strip()

        if choice == "1":
            print("\n--- THÊM SÁCH MỚI ---")
            book_id = input("Nhập mã sách: ").strip()
            title = input("Nhập tên sách: ").strip()
            author = input("Nhập tác giả: ").strip()
            try:
                quantity = int(input("Nhập số lượng: "))
                library.add_book(book_id, title, author, quantity)
            except ValueError as e:
                print(f"-> Lỗi nhập liệu: Vui lòng nhập số nguyên hợp lệ! Cụ thể: {e}")

        elif choice == "2":
            library.view_books()

        elif choice == "3":
            book_id = input("Nhập mã sách cần tìm: ").strip()
            library.search_book(book_id)

        elif choice == "4":
            book_id = input("Nhập mã sách cần xóa: ").strip()
            library.delete_book(book_id)

        elif choice == "5":
            print("\n--- THÊM SINH VIÊN MỚI ---")
            student_id = input("Nhập mã sinh viên: ").strip()
            name = input("Nhập họ tên: ").strip()
            class_name = input("Nhập lớp: ").strip()
            library.add_student(student_id, name, class_name)

        elif choice == "6":
            library.view_students()

        elif choice == "7":
            student_id = input("Nhập mã sinh viên cần tìm: ").strip()
            library.search_student(student_id)

        elif choice == "8":
            student_id = input("Nhập mã sinh viên cần xóa: ").strip()
            library.delete_student(student_id)

        elif choice == "9":
            print("\n--- MƯỢN SÁCH ---")
            student_id = input("Nhập mã sinh viên mượn: ").strip()
            book_id = input("Nhập mã sách muốn mượn: ").strip()
            library.borrow_book(student_id, book_id)

        elif choice == "10":
            print("\n--- TRẢ SÁCH ---")
            student_id = input("Nhập mã sinh viên trả: ").strip()
            book_id = input("Nhập mã sách muốn trả: ").strip()
            library.return_book(student_id, book_id)

        elif choice == "0":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý thư viện!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 0 đến 10!")

if __name__ == "__main__":
    main()