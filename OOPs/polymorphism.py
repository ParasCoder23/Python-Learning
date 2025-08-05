class Bird:
    def sound(self):
        print("Tweet")

class Parrot(Bird):
    def sound(self):
        print("Squawk")

def make_sound(animal):
    animal.sound()

# parrot = Bird()
# def m():
#    return parrot.sound()

# m()

make_sound(Parrot())  # Squawk