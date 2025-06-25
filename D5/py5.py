# Python POO


class Person:
    def __init__(self, name, last_name, birth_date):
        self.name = name
        self.last_name = last_name
        self.birth_date = birth_date

    def current_age(self):
        from datetime import datetime

        today = datetime.now()
        birth_date = datetime.strptime(self.birth_date, "%Y-%m-%d")
        age = (
            today.year
            - birth_date.year
            - ((today.month, today.day) < (birth_date.month, birth_date.day))
        )
        return age

    def __str__(self):
        return f"{self.name} {self.last_name}, born on {self.birth_date}, is {self.current_age()} years old."

    def __repr__(self):
        return f"Person(name={self.name}, last_name={self.last_name}, birth_date={self.birth_date})"


# Example usage:
# person = Person("John", "Doe", "1990-01-01") #Year-Month-Day format
# print(person)  # Output: John Doe, born on 1990-01-01, is 33 years old.
# print(repr(person))  # Output: Person(name=John, last_name=Doe, birth_date=1990-01-01)
# print(f"Current age: {person.current_age()}")  # Output: Current age: 33
# ---------------------------------------------------------------------------------------------------------------------------------------------------------- #


class Student(Person):
    def __init__(self, name, last_name, birth_date, student_id):
        super().__init__(name, last_name, birth_date)
        self.student_id = student_id

    def __str__(self):
        return f"{super().__str__()} Student ID: {self.student_id}"

    def __repr__(self):
        return f"Student(name={self.name}, last_name={self.last_name}, birth_date={self.birth_date}, student_id={self.student_id})"


# Example usage:
# student = Student("Jane", "Doe", "1995-05-15", "S12345")
# print(student)  # Output: Jane Doe, born on 1995-05-15, is 28 years old. Student ID: S12345
# print(repr(student))  # Output: Student(name=Jane, last_name=Doe, birth_date=1995-05-15, student_id=S12345)
# print(f"Current age: {student.current_age()}")  # Output: Current age: 28
# ---------------------------------------------------------------------------------------------------------------------------------------------------------- #


class Bird:
    def __init__(self, name, color):
        self.name = name
        self.color = color

    def chirp(self):
        return f"{self.name} is chirping."

    def fly(self):
        return f"{self.name} is flying."

    @property  # it allows you to define a method that can be accessed like an attribute, # it is used to create read-only attributes or to compute values dynamically
    def description(self):
        return f"{self.name} is a {self.color} bird."

    @classmethod  # it cannot access instance variables, but can access class variables, # it is used for factory methods that create instances of the class
    def from_string(cls, bird_string):
        name, color = bird_string.split(", ")
        return cls(name, color)

    @staticmethod  # it cannot access class or instance variables, # it is used for utility functions that do not depend on class or instance state
    def bird_info():
        return (
            "Birds are warm-blooded vertebrates that have feathers, wings, and beaks."
        )


# terrance = Bird("Terrance", "Red")
# chuck = Bird("Chuck", "Black")
# print(terrance.chirp())  # Output: Terrance is chirping.
# print(chuck.fly())  # Output: Chuck is flying.
# print(Bird.bird_info())  # Output: Birds are warm-blooded vertebrates that have feathers, wings, and beaks.
# bird_from_string = Bird.from_string("Tweety, Yellow")
# print(bird_from_string.description)  # Output: Tweety is a Yellow bird.
# print(terrance.description)  # Output: Terrance is a Red bird.


class Parrot(Bird):
    def __init__(self, name, color, can_talk=False):
        super().__init__(name, color)
        self.can_talk = can_talk

    def chirp(self):
        return f"{self.name} is chirping happily."

    def talk(self):
        if self.can_talk:
            return f"{self.name} is talking."
        else:
            return f"{self.name} cannot talk."


# coco = Parrot("Coco", "Green", can_talk=True)
# print(coco.talk())  # Output: Coco is talking.
# coco.fly()  # Output: Coco is flying.
# print(coco.description)  # Output: Coco is a Green bird.
# larry = Parrot("Larry", "Orange", can_talk=False)
# print(larry.talk())  # Output: Larry cannot talk.
# larry.chirp()  # Output: Larry is chirping happily.
# print(larry.description)  # Output: Larry is a Orange bird.


# Polymorphism: the ability to use a single interface to represent different data types, # it allows methods to be used interchangeably across different classes
def make_bird_chirp(bird):
    if isinstance(bird, Bird):
        return bird.chirp()
    else:
        return "This is not a bird."


# Example usage:
# print(make_bird_chirp(terrance))  # Output: Terrance is chirping
# print(make_bird_chirp(coco))  # Output: Coco is chirping happily.
# print(make_bird_chirp("Not a bird"))  # Output: This is not a bird.

# Cohesion: the degree to which the elements of a module belong together, # high cohesion means that a class or module has a single, well-defined purpose
# Coupling: the degree of interdependence between modules, # low coupling means that classes or modules are independent and can be changed without affecting others
# Encapsulation: the bundling of data and methods that operate on that data within a single unit, # it restricts direct access to some of an object's components, which is a means of preventing unintended interference and misuse
# Inheritance: the mechanism by which one class can inherit attributes and methods from another class, # it allows for code reuse and the creation of hierarchical relationships between classes
# Abstraction: the concept of hiding the complex implementation details and showing only the essential features of an object, # it allows for simplifying complex systems by breaking them down into manageable parts
# ---------------------------------------------------------------------------------------------------------------------------------------------------------- #

# Dunder methods (double underscore methods) are special methods in Python that start and end with double underscores. They allow you to define the behavior of your objects
# for built-in operations like addition, subtraction, string representation, etc.
# Common dunder methods include:

# __init__ (constructor), __str__ (string representation), __repr__ (official string representation), __add__ (addition), __sub__ (subtraction), __mul__ (multiplication), etc.
# They are used to customize the behavior of your classes and make them more Pythonic.
# Example of a class with dunder methods:


class Vector:
    def __init__(
        self, x, y
    ):  # Constructor method, # it is called when you create a new instance of the class
        self.x = x
        self.y = y

    def __str__(
        self,
    ):  # String representation of the object, # it is used when you print the object or use str() on it
        return f"Vector({self.x}, {self.y})"

    def __add__(
        self, other
    ):  # Overloading the + operator, # allows you to define how two Vector objects should be added together
        if isinstance(other, Vector):
            return Vector(self.x + other.x, self.y + other.y)
        return NotImplemented

    def __sub__(
        self, other
    ):  # Overloading the - operator, # allows you to define how two Vector objects should be subtracted
        if isinstance(other, Vector):
            return Vector(self.x - other.x, self.y - other.y)
        return NotImplemented

    def __mul__(
        self, scalar
    ):  # Overloading the * operator, # allows you to define how a Vector object should be multiplied by a scalar (int or float)
        if isinstance(scalar, (int, float)):
            return Vector(self.x * scalar, self.y * scalar)
        return NotImplemented

    def __repr__(
        self,
    ):  # Official string representation of the object, # it is used for debugging and logging purposes
        return f"Vector(x={self.x}, y={self.y})"

    def __eq__(
        self, other
    ):  # Overloading the == operator, # allows you to define how two Vector objects should be compared for equality
        if isinstance(other, Vector):
            return self.x == other.x and self.y == other.y
        return NotImplemented

    def __ne__(
        self, other
    ):  # Overloading the != operator, # allows you to define how two Vector objects should be compared for inequality
        if isinstance(other, Vector):
            return not self.__eq__(other)
        return NotImplemented

    def __lt__(
        self, other
    ):  # Overloading the < operator, # allows you to define how two Vector objects should be compared for less than
        if isinstance(other, Vector):
            return (self.x**2 + self.y**2) < (other.x**2 + other.y**2)
        return NotImplemented

    def __le__(
        self, other
    ):  # Overloading the <= operator, # allows you to define how two Vector objects should be compared for less than or equal to
        if isinstance(other, Vector):
            return (self.x**2 + self.y**2) <= (other.x**2 + other.y**2)
        return NotImplemented

    def __gt__(
        self, other
    ):  # Overloading the > operator, # allows you to define how two Vector objects should be compared for greater than
        if isinstance(other, Vector):
            return (self.x**2 + self.y**2) > (other.x**2 + other.y**2)
        return NotImplemented

    def __ge__(
        self, other
    ):  # Overloading the >= operator, # allows you to define how two Vector objects should be compared for greater than or equal to
        if isinstance(other, Vector):
            return (self.x**2 + self.y**2) >= (other.x**2 + other.y**2)
        return NotImplemented

    def __hash__(
        self,
    ):  # Overloading the hash function, # allows you to define how a Vector object should be hashed, useful for using Vector objects as keys in dictionaries or sets
        return hash((self.x, self.y))

    def __bool__(
        self,
    ):  # Overloading the bool function, # allows you to define how a Vector object should be evaluated in a boolean context
        return (
            self.x != 0 or self.y != 0
        )  # A vector is considered True if it is not the zero vector (0, 0)

    def __len__(
        self,
    ):  # Overloading the len function, # allows you to define how the length of a Vector object should be calculated
        return int((self.x**2 + self.y**2) ** 0.5)


# Example usage:
# v1 = Vector(3, 4)
# v2 = Vector(1, 2)
# print(v1)  # Output: Vector(3, 4)
# print(v2)  # Output: Vector(1, 2)
# v3 = v1 + v2
# print(v3)  # Output: Vector(4, 6)
# v4 = v1 - v2
# print(v4)  # Output: Vector(2, 2)
# v5 = v1 * 2
# print(v5)  # Output: Vector(6, 8)
# v6 = v1 * 0.5
# print(v6)  # Output: Vector(1.5, 2.0)
# print(repr(v1))  # Output: Vector(x=3, y=4)
# print(v1 == v2)  # Output: False
# print(v1 != v2)  # Output: True
# print(v1 < v2)  # Output: False
# print(v1 <= v2)  # Output: False
# print(v1 > v2)  # Output: True
# print(v1 >= v2)  # Output: True
# print(hash(v1))  # Output: A unique hash value for the vector
# print(bool(v1))  # Output: True
# print(bool(Vector(0, 0)))  # Output: False
# # Using len() on a Vector object
# print(len(v1))  # Output: 5 (the length of the vector calculated using the Pythagorean theorem)
# # Using Vector objects in a set
# vector_set = {v1, v2, v3}
# print(vector_set)  # Output: {Vector(3, 4), Vector(1, 2), Vector(4, 6)}
# # Using Vector objects as keys in a dictionary
# vector_dict = {v1: "Vector 1", v2: "Vector 2"}
# print(vector_dict)  # Output: {Vector(3, 4): 'Vector 1', Vector(1, 2): 'Vector 2'}
# ---------------------------------------------------------------------------------------------------------------------------------------------------------- #


class Person:
    def __init__(self, name, last_name):
        self.name = name
        self.last_name = last_name


class Client(Person):
    def __init__(self, name, last_name, account_number, balance):
        super().__init__(name, last_name)
        self.account_number = account_number
        self.balance = balance

    def __str__(self):
        return f"Client: {self.name} {self.last_name}, Account: {self.account_number}, Balance: ${self.balance:.2f}"

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return f"Deposited ${amount:.2f}. New balance: ${self.balance:.2f}."
        else:
            return "Deposit amount must be positive."

    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            return f"Withdrew ${amount:.2f}. New balance: ${self.balance:.2f}."
        elif amount > self.balance:
            return "Insufficient funds for withdrawal."
        else:
            return "Withdrawal amount must be positive."


def create_client():
    name = input("Enter your name: ")
    last_name = input("Enter your last name: ")
    account_number = input("Enter your account number: ")
    balance = float(input("Enter your initial balance: "))
    return Client(name, last_name, account_number, balance)


def start():
    client = create_client()
    print(client)
    option = ""

    while option.upper() != "S":
        print("Choose: Deposit (D), Withdraw (R), or Exit (S)")
        option = input().upper()

        if option == "D":
            amount = float(input("Amount to deposit: "))
            print(client.deposit(amount))
        elif option == "R":
            amount = float(input("Amount to withdraw: "))
            print(client.withdraw(amount))
        print(client)

    print("Thank you for banking with us!")


# Uncomment the line below to run the client banking system
start()
