class Cat:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        print(f"I am {self.name} and I am {self.age} years old.")

    def make_sound(self):
        print("Meow!")
    
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def info(self):
        print(f"I am {self.name} and I am {self.age} years old.")
    
    def make_sound(self):
        print("Woof!")
    
cat_1 = Cat("Whiskers", 3)
dog_1 = Dog("Buddy", 5)
cat_1.info()
cat_1.make_sound()
dog_1.info()

    
