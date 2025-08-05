class Animal:
    def speak(self):
        print("Animal sound")
    
    def bark(self, name, breed):
        print(f"Animal barks : {name} and bread is : {breed}")

class Cat(Animal):
    def speak(self):
        print("Meow!")

cat1 = Cat()
cat1.speak()
cat1.bark("Jenny", "Pug")