
books = [
     {'genre': 'поэзия', 'number': '978-5-1000-1234-7', 'title': 'Евгений Онегин', 'author': 'Александр Пушкин'},
     {'genre': 'фэнтези', 'number': '88006', 'title': 'Властелин колец', 'author': 'Джон Р. Р. Толкин'},
     {'genre': 'детектив', 'number': 'D-1122', 'title': 'Безмолвный свидетель', 'author': 'Агата Кристи'}]

directories = {
     '1': ['978-5-1000-1234-7', '88006'],
     '2': ['D-1122'],
     '3': []}

def book_info(books_list):
    book_number = input("Введите номер книги: ")
    book = None
    for b in books_list:
        if b['number'] == book_number:
            book = b
            break
    if book:
        print(f"Название книги: {book['title']}")
        print(f"Автор: {book['author']}")
    else:
        print("Книга не найдена в базе")

def shelf(books_list, shelfs):
    book_title = input("Введите название книги: ")
    book_num = None
    for b in books_list:
        if b['title'] == book_title:
            book_num = b['number']
            break
    if not book_num:
        print("Книга не найдена в базе")
    found_shelf = None
    for shelf_num, books_on_shelf in shelfs.items():
        if book_num in books_on_shelf:
            found_shelf = shelf_num
            break
    if found_shelf:
        print(f"Номер полки: {found_shelf}")          

def all(books_list, shelfs):
    print("Результат: ")
    for book in books_list:
        shelf_number = None
        for shelf_num, books_on_shelf in shelfs.items():
            if book['number'] in books_on_shelf:
                shelf_number = shelf_num
                break
        print(f"№: {book['number']}, жанр: {book['genre']}, "
              f"название: {book['title']}, автор: {book['author']}, "
              f"полка хранения: {shelf_number}")

def add_shelf(shelfs):
    shelf_number = input("Введите номер полки: ")
    if shelf_number in shelfs:
        existing_shelves = ", ".join(sorted(shelfs.keys(), key=int))
        print(f"Такая полка уже существует. Текущий перечень полок: {existing_shelves}.")
    else:
        shelfs[shelf_number] = []
        all_shelves = ", ".join(sorted(shelfs.keys(), key=int))
        print(f"Полка добавлена. Текущий перечень полок: {all_shelves}.")

def del_shelf(shelfs):
    shelf_number = input("Введите номер полки: ")
    if shelf_number not in shelfs:
        existing_shelves = ", ".join(sorted(shelfs.keys(), key=int))
        print(f"Такой полки не существует. Текущий перечень полок: {existing_shelves}.")
        return
    if len(shelfs[shelf_number]) > 0:
        existing_shelves = ", ".join(sorted(shelfs.keys(), key=int))
        print(f"На полке есть книги, удалите их перед удалением полки. Текущий перечень полок: {existing_shelves}.")
    else:
        del shelfs[shelf_number]
        if shelfs:  
            all_shelves = ", ".join(sorted(shelfs.keys(), key=int))
            print(f"Полка удалена. Текущий перечень полок: {all_shelves}.")
        else:  
            print("Полка удалена. Полок больше нет.")

while True:
    command = input("Введите команду: ")
    match command:
        case "book_info":
            book_info(books)
        case "shelf":
            shelf(books, directories)
        case "all":
            all(books, directories)
        case "add_shelf":
            add_shelf(directories)
        case "del_shelf":
            del_shelf(directories)
        case "q":
            print("До свидания!")
            break
        case _:
            print("Неизвестная команда. Доступные команды: book_info, shelf, all, add_shelf, del_shelf, q")
