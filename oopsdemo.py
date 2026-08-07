# OOPS = object oriented programming
# what is object ?
# characteristic
# behaviour

# ballpen = width, height, length, write()

# Human = name, age, height, weight  speak, run

class Human:
    def __init__(self,name, age):
        self.name = name
        self.age = age

    def speak(self, content):
        print(f"{self.name} : {content}")


class Employee(Human):
    pass

h1 = Employee("Vaibhav", 36)
h2 = Employee("Sanjay", 40)

h1.speak("Hello guys")
h2.speak("Hello Vaibhav! How r u?")
h1.speak("hello Sanjay. i am great")
#



