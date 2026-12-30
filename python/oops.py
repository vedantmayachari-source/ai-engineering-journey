class Student:
    name = "khan" # class attribute
    def __int__(self): # default constructor 
         print("nkmsc")
    def __init__(self, name, marks): # paramterised constructor
         self.name = name
         self.marks = marks
         print("adding a student")

 
    

s1 = Student("vedant",99)
print(s1.name,s1.marks)
s2 = Student("vdm",90)
print(s2.name,s2.marks)
# print(s1.name)

class car:

    color = "blue"
    brand = "mercedes"

car1 = car()
print(car1.brand)
print(car1.color)

class student:

 def __init__(self, name, marks): # paramterised constructor
          self.name = name
          self.marks = marks

 def hello(self):
      print("hello",self.name)

 def getmarks(self):
      print("marks :",self.marks)


s1 = student("vedant",99)
s1.hello()
s1.getmarks()


class Student:
    def __int__(self,name,m1,m2,m3):
        self.name = name
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3

    def averagemarks(self,m1,m2,m3):
         self.totalmarks = m1+m1+m3
         print("avg marks :",self.totalmarks)

s1 = Student()
s1.averagemarks(90,80,70)

class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    @staticmethod # decorator  # functions doesnt need self parameter
    def hello():
     print("hello")

    def getavg(self):
         sum = 0
         for val in self.marks:
           sum += val
         print("hi",self.name,"avg score",sum/3)
     
s1 = Student("vedant",[90,80,70])

s1.getavg()
s1.hello()


class account:
     def __init__(self,acc_no,balance):
          self.balance = balance
          self.acc_no = acc_no

     def credit(self,amount):
       self.balance += amount
       print("|| Amount credited : Rs",amount)

     def debit(self,amount):
         self.balance -= amount
         print("|| Amount deducted : Rs",amount)

     def check_balance(self):
         print("|| balance : Rs ",self.balance)

A1 = account(101,40000)

A1.check_balance()
A1.credit(50000)
A1.debit(6000)
A1.check_balance()


# del keyword  for delete entire obj or obj properties

del s1.name
del s1

class student:
    def __init__(self,r,m):
        self.roll_no = r
        self.marks = m

s1 = student(12,99)
print(s1.marks)
print(s1.roll_no)

del s1
print(s1)

# concept of public and private attributes

# for making any attribute in python  just add two underscoress
# same for making methods also private 

class car:
    @staticmethod
    def start():
        print("car started")
    @staticmethod
    def stop():
        print("car stopped")
    def color(self,color):
       self.color = color 
       print(color)
class toyota(car):
    def __init__(self,brand):
     self.brand = brand

class fortuner(toyota):
   
   def __init__(self,type,brand):
      super().__init__(brand)
      self.type = type
car2 = fortuner("diesel","vdm")
print(car2.start())
print(car2.brand)


class A:
    var1 = "welcome to class A"

class B:
    var2 = "welcome to class B"

class C(A,B):
    varc = "welcome to class c"

c1 = C()
print(c1.var1)

SUPER METHOD : USED TO ACCES THE PARENT CLASS

class person:
    name = "anoynymous"

    def changename(self,name):
        self.name = name
p1 = person()
print(p1.name)
p1.changename("vdm")
print(p1.name)
print(person.name)  # here original class attribute name doesnt get changed


class person:
    name = "anoynymous"

    def changename(self,name):
        person.name = name  # class attribute got changed
p1 = person()
print(p1.name)
p1.changename("vdm")
print(p1.name)
print(person.name) 

# 2nd method


class person:
    name = "anoynymous"

    def changename(self,name):
        self.__class__.name = "rahul"
p1 = person()
print(p1.name)
p1.changename("vdm")
print(p1.name)
print(person.name) 

# now another method class methods


class person:
    name = "anoynymous"

    @classmethod    # directly class attribute got changed
    def changename(cls,name):
        cls.name = name
p1 = person()
print(p1.name)
p1.changename("vdm")
print(p1.name)
print(person.name) 

#  PROPERTY DECORATOR

class student:
    def __init__(self,phy,chem,bio):
        self.phy = phy
        self.chem = chem
        self.bio = bio
    @property
    def percentage(self):
        return str((self.phy+self.chem+self.bio)/3) +"%"
        
s1 = student(23,24,25)
print(s1.percentage)
s1.phy = 90
print(s1.percentage)

class complex:
    def __init__(self,real,img):
        self.real = real
        self.img = img

    def shownum(self):
          print(self.real,"i","+",self.img,"j")

    def add(self,num2):
        newreal = self.real + num2.real
        newimg = self.img + num2.img
        return complex(newreal,newimg)

num1 = complex(2,4)
num1.shownum()

num2 = complex(4,2)
num2.shownum()

num3 = num1.add(num2)
num3.shownum()

class circle:

    def __init__(self,radius):
        self.radius = radius

    
    def area(self):
        print('area')
        return (22/7)*self.radius**2

    
    def perimeter(self):
        print("permeter")
        return 2**self.radius

c1 = circle(3)
print(c1.area())
print(c1.perimeter())

c1 = circle(3)
print(c1.area())
print(c1.perimeter())
c2 = circle(5)
print(c2.area())
print(c2.perimeter())


class employee:
    def __init__(self,role,dept,sal):
        self.role = role
        self.department = dept
        self.salary = sal

    def showdetails(self):
        print("role of emplyee :",self.role)
        print("dept of emplyee :",self.department)
        print("sal of emplyee :",self.salary)

class engineer(employee):
    def __init__(self,name,age):
        self.name = name
        self.age = age
        super().__init__("engineer","computer",40000)
       



e2 = engineer("vdm",23)
print(e2.showdetails())

class order:
    def __init__(self,item,price):
        self.item = item
        self.price = price
    def __gt__(self,ord2):
        return self.price > ord2.price

ord1 = order("biscuit",10)
ord2 = order("chips",20) 

print(ord1>ord2)


    