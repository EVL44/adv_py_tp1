class Student:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or len(value.strip()) == 0:
            raise ValueError("Name must be a non-empty string.")
        self.__name = value.strip()

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, value):
        if not isinstance(value, int):
            raise TypeError("Age must be an integer.")
        if not (5 <= value <= 100):
            raise ValueError("Age must be between 5 and 100.")
        self.__age = value

    def info(self):
        return f"Student Report: [Name: {self.name}, Age: {self.age}]"
    

try:
    s1 = Student("Abdelouahed", 20)
    print(s1.info())

    s1.age = 21
    print(f"Updated Age: {s1.age}")

    s1.name = "" 
except Exception as e:
    print(f"Error: {e}")