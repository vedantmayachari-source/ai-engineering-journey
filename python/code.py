print("hello world")
print("vedant mayachari","com c")
age = 22
name = "vedant"
print("Name : ",name,"Age :",age)
print(type(name))
print(type(age))

input("enter your name : ")

name = input("Enter your name :")

# conactenation ===========================
# 
print("hello " + name)



# type casting ===================
# 
age = input("enter your age :")
new_age = int(age)
print(new_age + 128)
print(float(age))


Num1 = input("enter first number :")
Num2 = input("enter second number :")

sum = Num1 + Num2
print("sum of numbers is :",sum)

# string operations 
# 
name = "ttony stark"
print(name.upper())
print(name.lower())

print(name.find("ark"))  #index number

# replace
# 
print(name.replace("ttony stark","iron man"))
print(name.replace("stark","ironman"))

# check for presemce

print('s'in name)
print('x' in name)

# in is a keyworkds defined  in python 
# python has  various dictionaries

# in , true , false is a operator cannot use it
#  as vairable in python

a = int(input("enter first product price"))

b = int(input("enter second product price"))

c = int(input("enter third product price"))

print("bill",a+b+c)
avg= int( a+b+c/3)
print(avg)


superhero = input("enter name")

print('s' in superhero)



# arithmetic operators

#   + is operator 2 is operand

print(5+3)
print(5-3)
print(5/3)
print(5*3)
print(5%3)
print(5//3)
print(5 ** 3)
print(5 ** 4)  # raisse to the power

# # assignment operator

cgpa = 9.6

x = 1
x = x+5  # it becomes 6

x+=5

x-=1
x *= 5
print(x)

# operator precedence

# like bodmas in python
#  * , / , >> + - muliply has more
#  priority than plus and minus

# can use (pranathesis) brackets for our specific answer

ans = 5+3*5
print (ans)

#comparison operators
print(3>2)

#  = single = is for assigning

# logical operator

#or and   st1 or st2 but st should be in bbolean format
st1 = (3>5)
st2 = (9>=6)

print(st1 or st2)
print((3>5 ) or (5<3))

# condtional statements use colon after if and else

age = 24

if age >= 18:
 print("person is eligible for vote")
else:
 print("not eligible")


# =====  CALCULATOR

a = int(input("enter a value"))
b = int(input("enter a value"))

operation = input("enter a operation +   -   *  / ")

if operation == "+":
    print(a+b)
elif operation =="-":
    print(a-b)
elif operation =="/":
    if a>b:
        print(a/b)
    else:
        print("please enter 1st value bigger")
elif operation =="*":
     print(a*b)

# while loop

counter = 1
while counter <=5:
    print("hello world")
    counter +=1


i = 1
while i <= 5:
    print(i * "*") # whenever and ineteger in multiplied with string string is print that much timeas
    i +=1 

for i in range(5):
 print(i)   

for i in range(0,10):
  if i %2 == 0:
   print("even :",i)
  else:
    print("odd  :",i)

for i in range (1,10,2):
  print(i)

for i in range(3,21,3):
#  print(i)

 for i in range(1,50):
   if (i == 21):
     continue
   if(i%3 == 0):   # for skipping continue  is used
     print(i)

print("out of the loop")

for i in range(20):
    if (i%2 != 0):
        print("odd number : ",i)  
        


for i in range(1,57):
    print("57*",i,"=",i*57)
    if(i==10):
        break

for i in range(3,50):
    if(i == 15):
        continue
    if(i%3==0):
        print(i)

a = int(input())
b = int(input())

for i in range(1,1000):
    if (i%a==0 and i%b==0):
        print(i)
        break

marks = [12,23,24,24,23]

print(marks,type(marks),len(marks),marks[0],marks[-1])  # -1 is for last index -2 is fpr second last index

# # slicing a list

print(marks[0:3])

for score in marks:
    print(score)

    # list operations

marks.append(50)
print(marks)

marks.insert(1,32)
print(marks)

print(32 in marks)

marks.clear()
print(len(marks))
# \

# # tuple

marks = (30,32,33,34,35,32)  # wihtout prenthesis tuple also can be defined

print(marks[2])

print(marks.count(32))
print(marks.index(32))

marks[0] = 100

print(marks)

# sets  created using curly braces

marks = {32,39,98,45,50,98}

print(len(marks))  # only 5 comes length set do not store duplicate items

for score in marks:
    print(score)  # for storing unique items set is used no duplicate records




#  dictionaryyyy  

# key value paris collection    

marks = {"maths":98,"physics":90,"chem":89}  # math:98 is a key value pair    math is a key and 98 is a value
print(marks,type(marks))  # values can be duplicated but not the keys
# is does not have index

print(marks["physics"])  # can add new key value pair

marks["english"] = 40

print(marks)

for key in marks:
    print(key,marks[key])

roll_no = {21,22,22,23,24,25,26}

print(roll_no)

employee = [(101,"alice",5000),(102,"asana",4000),(103,"alice",2300),(104,"alibhjbsjfb",500)]

print(employee)

emp_id = int(input("Enter the emp id"))
i = 0
for emp in employee:
    if emp[i] == emp_id:
        print(employee[i])



# function for calculatio of sum of two numbers         
def sum():
 sum = 0
 i = 0
 n= int(input("enter total no. of numbers"))
 for i in range(n):
    i = int(input("enter the number "))
    sum = sum+i

print("total sum",sum)  

def sum(a,b):  # defining the functionig
    print(a+b)

(sum(1,9)) # calling the function


def calc_gst(price):
    New_price = price + price * 0.18
    print(New_price)

calc_gst(2000)

# these were user defined fuctions

# now we have inbuilt fucntionss  like

#  print , len , min , max , avg ,type 

# module functions :  collection of related functions

# # maths module
import math
print(dir(math))

from math import sqrt

print(sqrt(763673))

import random
print(random.randint(1,10))


def Waf(a):

    if a%2 ==0:
        print("no is  even")
    else:
        print("no. is odd")

Waf(10)
Waf(6)
Waf(123)

def Waf(String):
#     if tring


# guessing game

 import random

def play_game():
    lucky_number = random.randint(1,50)

    while True:
        user_num = int(input("Guess the lucky Numbaer : "))

        if user_num == lucky_number:
           print(" wooho Won the  game ")
           break
        elif user_num < lucky_number:
            print(" too less number")
        else :
            print(" too high number")
    print("thank YOu")

play_game()

class Student:
    name = "khan" # class attribute
    def __int__(self): # default constructor 
         print("nkmsc")
    def __init__(self, name, marks): # paramterised constructor
         self.name = name
         self.marks = marks
         print("adding a student")

 
    

# s1 = Student("vedant",99)
# print(s1.name,s1.marks)
# s2 = Student("vdm",90)
# print(s2.name,s2.marks)
# # print(s1.name)

# class car:

#     color = "blue"
#     brand = "mercedes"

# car1 = car()
# print(car1.brand)
# print(car1.color)

# class student:

#  def __init__(self, name, marks): # paramterised constructor
#           self.name = name
#           self.marks = marks

#  def hello(self):
#       print("hello",self.name)

#  def getmarks(self):
#       print("marks :",self.marks)


# s1 = student("vedant",99)
# s1.hello()
# s1.getmarks()


# class Student:
#     def __int__(self,name,m1,m2,m3):
#         self.name = name
#         self.m1 = m1
#         self.m2 = m2
#         self.m3 = m3

#     def averagemarks(self,m1,m2,m3):
#          self.totalmarks = m1+m1+m3
#          print("avg marks :",self.totalmarks)

# s1 = Student()
# s1.averagemarks(90,80,70)

# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks

#     @staticmethod # decorator  # functions doesnt need self parameter
#     def hello():
#      print("hello")

#     def getavg(self):
#          sum = 0
#          for val in self.marks:
#            sum += val
#          print("hi",self.name,"avg score",sum/3)
     
# s1 = Student("vedant",[90,80,70])

# s1.getavg()
# s1.hello()


# class account:
#      def __init__(self,acc_no,balance):
#           self.balance = balance
#           self.acc_no = acc_no

#      def credit(self,amount):
#        self.balance += amount
#        print("|| Amount credited : Rs",amount)

#      def debit(self,amount):
#          self.balance -= amount
#          print("|| Amount deducted : Rs",amount)

#      def check_balance(self):
#          print("|| balance : Rs ",self.balance)

# A1 = account(101,40000)

# A1.check_balance()
# A1.credit(50000)
# A1.debit(6000)
# A1.check_balance()


# del keyword  for delete entire obj or obj properties

# del s1.name
# del s1

# class student:
#     def __init__(self,r,m):
#         self.roll_no = r
#         self.marks = m

# s1 = student(12,99)
# print(s1.marks)
# print(s1.roll_no)

# del s1
# print(s1)

# concept of public and private attributes

# for making any attribute in python  just add two underscoress
# same for making methods also private 

# class car:
#     @staticmethod
#     def start():
#         print("car started")
#     @staticmethod
#     def stop():
#         print("car stopped")
#     def color(self,color):
#        self.color = color 
#        print(color)
# class toyota(car):
#     def __init__(self,brand):
#      self.brand = brand

# class fortuner(toyota):
   
#    def __init__(self,type,brand):
#       super().__init__(brand)
#       self.type = type
# car2 = fortuner("diesel","vdm")
# print(car2.start())
# print(car2.brand)


# class A:
#     var1 = "welcome to class A"

# class B:
#     var2 = "welcome to class B"

# class C(A,B):
#     varc = "welcome to class c"

# c1 = C()
# print(c1.var1)

# SUPER METHOD : USED TO ACCES THE PARENT CLASS

# class person:
#     name = "anoynymous"

#     def changename(self,name):
#         self.name = name
# p1 = person()
# print(p1.name)
# p1.changename("vdm")
# print(p1.name)
# print(person.name)  # here original class attribute name doesnt get changed


# class person:
#     name = "anoynymous"

#     def changename(self,name):
#         person.name = name  # class attribute got changed
# p1 = person()
# print(p1.name)
# p1.changename("vdm")
# print(p1.name)
# print(person.name) 

# # 2nd method


# class person:
#     name = "anoynymous"

#     def changename(self,name):
#         self.__class__.name = "rahul"
# p1 = person()
# print(p1.name)
# p1.changename("vdm")
# print(p1.name)
# print(person.name) 

# # now another method class methods


# # class person:
# #     name = "anoynymous"

# #     @classmethod    # directly class attribute got changed
# #     def changename(cls,name):
# #         cls.name = name
# # p1 = person()
# # print(p1.name)
# # p1.changename("vdm")
# # print(p1.name)
# # print(person.name) 

# #  PROPERTY DECORATOR

# # class student:
# #     def __init__(self,phy,chem,bio):
# #         self.phy = phy
# #         self.chem = chem
#         self.bio = bio
#     @property
#     def percentage(self):
#         return str((self.phy+self.chem+self.bio)/3) +"%"
        
# s1 = student(23,24,25)
# print(s1.percentage)
# s1.phy = 90
# print(s1.percentage)

# class complex:
#     def __init__(self,real,img):
#         self.real = real
#         self.img = img

#     def shownum(self):
#           print(self.real,"i","+",self.img,"j")

#     def add(self,num2):
#         newreal = self.real + num2.real
#         newimg = self.img + num2.img
#         return complex(newreal,newimg)

# num1 = complex(2,4)
# num1.shownum()

# num2 = complex(4,2)
# num2.shownum()

# num3 = num1.add(num2)
# num3.shownum()

# class circle:

#     def __init__(self,radius):
#         self.radius = radius

    
#     def area(self):
#         print('area')
#         return (22/7)*self.radius**2

    
#     def perimeter(self):
#         print("permeter")
#         return 2**self.radius

# c1 = circle(3)
# print(c1.area())
# print(c1.perimeter())

# c1 = circle(3)
# print(c1.area())
# print(c1.perimeter())
# c2 = circle(5)
# print(c2.area())
# print(c2.perimeter())


# class employee:
#     def __init__(self,role,dept,sal):
#         self.role = role
#         self.department = dept
#         self.salary = sal

#     def showdetails(self):
#         print("role of emplyee :",self.role)
#         print("dept of emplyee :",self.department)
#         print("sal of emplyee :",self.salary)

# class engineer(employee):
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#         super().__init__("engineer","computer",40000)
       



# e2 = engineer("vdm",23)
# print(e2.showdetails())

# class order:
#     def __init__(self,item,price):
#         self.item = item
#         self.price = price
#     def __gt__(self,ord2):
#         return self.price > ord2.price

# ord1 = order("biscuit",10)
# ord2 = order("chips",20) 

# print(ord1>ord2)
    