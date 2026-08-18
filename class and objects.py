#class student:
#    def disolay(self):
 #       print("AIDS are good students")
#s1=student()
#s1.disolay()

class student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
        
    def display(self):
        print("Name:",self.name)
        print("Age:",self.age)
    s1=student("Pooji",20)
    s1.display()

##########################################################################
    