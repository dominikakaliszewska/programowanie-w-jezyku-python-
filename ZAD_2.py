class Student:
    def __init__(self, name):
        self.name = name
    def __str__(self):
        return f'Student: {self.name}  '

class Library:
    def __init__(self, city, street, zip_code, open_hours, phone):
        self.city = city
        self.street = street
        self.zip_code = zip_code
        self.open_hours = str(open_hours)
        self.phone = phone

    def __str__(self):
        return f'Library in {self.city}, {self.street}, {self.zip_code}, {self.open_hours}, {self.phone}'

class Employee:
    def __init__(self, first_name, last_name, hire_date, birth_date, city, street, zip_code, phone):
        self.first_name = first_name
        self.last_name = last_name
        self.hire_date = hire_date
        self.birth_date = birth_date
        self.city = city
        self.street = street
        self.zip_code = zip_code
        self.phone = phone

    def __str__(self):
        return f'Employee: {self.first_name}, {self.last_name}, {self.hire_date}, {self.birth_date}, {self.city}, {self.street}, {self.zip_code}, {self.phone}'

class Book:
    def __init__(self, library: Library, publication_date, author_name,  author_surname, number_of_pages):
        self.library = library
        self.publication_date = publication_date
        self.author_name = author_name
        self.author_surname = author_surname
        self.number_of_pages = number_of_pages

    def __str__(self):
        return f'Book: {self.library}, {self.publication_date}, {self.author_name}, {self.author_surname}, {self.number_of_pages}'


class Order:
    def __init__(self, employee: Employee, student, books: Book ):
        self.employee = employee
        self.student = student
        self.books = books

    def __str__(self):
        books_str = ''
        for book in self.books:
            books_str += f'{book}\n'
        return f'Order: {self.employee}, {self.student}, {books_str}'


#instancja Stworzyć 2 biblioteki (2 instancje klasy), 5 książek, 3 pracowników, 3 studentów, oraz 2 zamówienia.
student_1= Student("Adam")
student_2 = Student("Karolina")
student_3 = Student ("Miłosz")

Library_1= Library("Kraków","Osiedle Albertyńskie 22","31-878","10:00-18:00","792436034")
Library_2= Library("Kraków", "Osiedle Kocmyrzowskie","31-818","12:00-20:00","792435261")

employee_1= Employee("Dominika","Kaliszewska", "13-12-2025","04-03-1995","Kraków","Życzkowskiego","30-000","792425630")
employee_2= Employee("Anna","Nowak", "01-12-2025","04-03-1995","Kraków","Nowohucka","30-123","792425421")
employee_3= Employee("Adam","Kluczyk", "12-01-2025","04-03-1995","Kraków","Kowaliowa","31-123","555555555")

book_1= Book(Library_1, '01-02-1990', 'Henryk','Świtalski', 500)
book_2= Book(Library_1, '01-02-1990', 'Henryk','Witalski' ,300)
book_3= Book(Library_1, '01-02-1990', 'Henryk','Krakowski',200)
book_4= Book(Library_1, '01-02-1990', 'Henryk','Więckowski',152)
book_5= Book(Library_1, '01-02-1990', 'Henryk','Mirosławski',452)

order_1 = Order(employee_1, student_1, [book_2])
order_2 = Order(employee_2, student_2, [book_3,book_4,book_5])

print("Zamówienie 1: ", order_1)
print("Zamówienie 2: ", order_2)

