#bank account enscapulation
class Bank_Account:
    def __init__(self,account_holder,krapin,Id_number,balance,pin):
        self.account_holder= account_holder
        self.__krapin=krapin
        self.id_number=Id_number
        self.__balance=balance
        self.__pin=pin


        #authentication
    def authenticate(self,pin):
        return pin== self.__pin


        #check balance method
    def get_balance(self,pin):
        if not self.authenticate(pin):
            print("ACCESS DENIED.INVALID PIN")
        else:
            return self.__balance
    
    #withdraw
    def withdraw(self, amount,pin):
        if not self.authenticate(pin):
            print("ACCESS DENIED.INVALID PIN")
            return
        if amount > self.__balance:
            print("Insufficient funds")
        elif amount <= 0:
            print("Invalid amount")
        else:
            self.__balance -=amount
            print(f"withdrew{amount} new balance is{self.__balance}")
        
    #deposit
    def deposit(self,amount,pin):
        if not self.authenticate(pin):
            print("ACCESS DENIED.INVALID PIN")
            return
        if amount > 0 :
            self.__balance += amount
            print(f"Deposited {amount}.New balance is {self.__balance}")
        else:
            print("Deposit must be positive")

my_account=Bank_Account("Waithera",6768890,67890,69000,1234)
my_account.withdraw(8000,1234)

#CART SYSTEM
class product:
    def __init__(self, product_id, product_name, quantity, price, max_per_user):
        self.product_name = product_name
        self.product_id = product_id
        self.__quantity = quantity
        self.price = price
        self.max_per_user = max_per_user

    def get_price(self):
        return self.price

    def get_stock(self):
        return self.__quantity

    def can_purchase(self, requested, already_in_cart):
        if requested + already_in_cart > self.max_per_user:
            return "Limit exceeded for this product."
        if requested > self.__quantity:
            return "Not enough stock"
        return "OK"

    def reduce_stock(self, amount):
        self.__quantity -= amount


class cartItem:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity

    def get_total(self):
        return self.product.get_price() * self.quantity


class cart:
    def __init__(self):
        self.items = {}

    def total_items(self):
        return sum(item.quantity for item in self.items.values())

    def add_product(self, product, quantity):
        if product is None:
            print("Product not found")
            return
        current_qty = self.items.get(product.product_id, cartItem(product, 0)).quantity

        result = product.can_purchase(quantity, current_qty)
        if result != "OK":
            print(result)
            return

        if product.product_id in self.items:
            self.items[product.product_id].quantity += quantity
        else:
            self.items[product.product_id] = cartItem(product, quantity)

        product.reduce_stock(quantity)
        print(f"{product.product_name} added to cart.")

    def view_cart(self):
        print("\nYour Cart:")
        if not self.items:
            print("Your cart is empty")
            return
        for item in self.items.values():
            print(f"{item.product.product_name} x{item.quantity} = KES {item.get_total()}")

    def get_total(self):
        return sum(item.get_total() for item in self.items.values())


p1 = product(1, "Milk", 500, 100, 20)
p2 = product(2, "Bread", 300, 120, 7)
p3 = product(3, "Rice", 200, 1500, 10)
p4 = product(4, "Wheat Flour", 1400, 200, 30)

Cart = cart()
Cart.add_product(p1, 5)
Cart.add_product(p2, 3)
Cart.view_cart()
print("Total: KES", Cart.get_total())
#employee salary system
#add more methods[]

class employee:
    def __init__(self, name, department, salary):
        self.name = name
        self.department = department
        self.__salary = salary
        self.allowances = {}
        self.deductions_dict = {}

    def add_allowance(self, name, amount):
        self.allowances[name] = amount

    def add_deduction(self, name, amount):
        self.deductions_dict[name] = amount

    def total_allowances(self):
        return sum(self.allowances.values())

    def total_deductions(self):
        return sum(self.deductions_dict.values())

    def final_salary(self):
        return self.__salary + self.total_allowances() - self.total_deductions()

    def payslip(self):
        print(f"Employee: {self.name}")
        print(f"Salary: {self.__salary}")
        print("\nAllowances:")
        for name, amount in self.allowances.items():
            print(f"  {name}: {amount}")
        print("\nDeductions:")
        for name, amount in self.deductions_dict.items():
            print(f"  {name}: {amount}")
        print("\nNet Salary:", self.final_salary())


emp1 = employee("Amina", "HR", 80000)
emp2 = employee("Frank", "Finance", 120000)
emp3 = employee("Martha", "IT", 125000)

emp2.add_allowance("housing", 50000)
emp2.add_deduction("SHA", 10000)
emp2.payslip()

'''#shape  basic inheritance
class Shape:
    def __init__(self):
        pass  

    def describe(self):
        return "I am a generic shape."


class Circle(Shape):
    def __init__(self, radius):
        super().__init__()       
        self.radius = radius

    def describe(self):
        return f"I am a Circle with radius {self.radius}."


class Square(Shape):
    def __init__(self, side):
        super().__init__()       
        self.side = side

    def describe(self):
        return f"I am a Square with side length {self.side}."



shape1=Circle()
shape1.describe'''

#question 17

from abc import ABC, abstractmethod

# Abstract Base Class
class Payment(ABC):
    @abstractmethod
    def pay(self, amount: float) -> None:
        pass


class CashPayment(Payment):
    def pay(self, amount: float) -> None:
        print(f" Cash payment of KES {amount:.2f} accepted. Please collect your receipt.")


class MobilePayment(Payment):
    def pay(self, amount: float) -> None:
        print(f" Mobile payment of KES {amount:.2f} sent successfully via M-Pesa!")



payments = [
    CashPayment(),
    MobilePayment(),
]

for payment in payments:
    payment.pay(1500.00)


#question 4
from abc import ABC, abstractmethod


class Transport(ABC):
    
    @abstractmethod
    def move(self):
        pass


class Car(Transport):
    def move(self):
        print("Car moves on roads using an engine.")


class Bicycle(Transport):
    def move(self):
        print("Bicycle moves by pedaling.")


t1 = Car()
t2 = Bicycle()

t1.move()
t2.move()
        
#question 3
class Animal:
    def __init__(self, name):  
        self.name = name

    def eat(self):
        print(f"{self.name} is eating.")

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)  
        self.breed = breed      

    def bark(self):
        print(f"{self.name} says Woof!")

class Cat(Animal):
    def __init__(self, name, indoor):
        super().__init__(name) 
        self.indoor = indoor

dog = Dog("Rex", "Labrador")
cat = Cat("Whiskers", True)

dog.eat()   
dog.bark()  
cat.eat()  

#question 16
from abc import ABC, abstractmethod
import math

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        result = self.width * self.height
        print(f"Rectangle area: {result}")
        return result

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        result = math.pi * self.radius ** 2
        print(f"Circle area: {result:.2f}")
        return result


# Usage
r = Rectangle(5, 3)
c = Circle(7)

r.area()   
c.area()  

#question 14

class GradeBook:
    def __init__(self, student_name):
        self.student_name = student_name
        self.marks = []

    def add_mark(self, mark):
        if 0 <= mark <= 100:
            self.marks.append(mark)
            print(f"Mark {mark} added for {self.student_name}.")
        else:
            print(f"Invalid mark: {mark}. Must be between 0 and 100.")

    def calculate_average(self):
        if not self.marks:
            print("No marks recorded yet.")
            return 0
        average = sum(self.marks) / len(self.marks)
        print(f"Average for {self.student_name}: {average:.2f}")
        return average

    def get_grade(self):
        average = sum(self.marks) / len(self.marks) if self.marks else 0
        if average >= 90:
            return "A"
        elif average >= 80:
            return "B"
        elif average >= 70:
            return "C"
        elif average >= 60:
            return "D"
        else:
            return "F"

    def display_report(self):
        print(f"\n--- Report for {self.student_name} ---")
        print(f"Marks     : {self.marks}")
        print(f"Average   : {sum(self.marks) / len(self.marks):.2f}" if self.marks else "Average   : N/A")
        print(f"Grade     : {self.get_grade()}")
        print(f"Highest   : {max(self.marks)}" if self.marks else "Highest   : N/A")
        print(f"Lowest    : {min(self.marks)}" if self.marks else "Lowest    : N/A")

student = GradeBook("Alice")

student.add_mark(85)
student.add_mark(92)
student.add_mark(78)
student.add_mark(95)
student.add_mark(110) 

student.display_report()
student.calculate_average()


#question 7
class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def __str__(self):
        return f'"{self.title}" by {self.author} ({self.year})'


class Library:
    def __init__(self, name):
        self.name = name
        self.__books = []

    def add_book(self, book):
        self.__books.append(book)
        print(f"Added: {book}")

    def remove_book(self, title):
        for book in self.__books:
            if book.title.lower() == title.lower():
                self.__books.remove(book)
                print(f"Removed: {book}")
                return
        print(f'Book "{title}" not found.')

    def search(self, title):
        for book in self.__books:
            if title.lower() in book.title.lower():
                print(f"Found: {book}")
                return book
        print(f'No book found with title "{title}".')
        return None

    def display_all(self):
        if not self.__books:
            print("No books in the library.")
            return
        print(f"\n--- {self.name} Collection ({len(self.__books)} books) ---")
        for i, book in enumerate(self.__books, start=1):
            print(f"  {i}. {book}")

    def total_books(self):
        return len(self.__books)



library = Library("Nairobi Library")

b1 = Book("1984",                  "George Orwell",    1949)
b2 = Book("To Kill a Mockingbird", "Harper Lee",       1960)
b3 = Book("The Great Gatsby",      "F. Scott Fitzgerald", 1925)
b4 = Book("Brave New World",       "Aldous Huxley",    1932)

library.add_book(b1)
library.add_book(b2)
library.add_book(b3)
library.add_book(b4)

library.display_all()

library.search("1984")
library.remove_book("The Great Gatsby")

library.display_all()
print("Total books:", library.total_books())









