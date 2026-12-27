# class Student:
#     def __init__(self):
#         print("Helloo Madhurii!!")
# s1 = Student()
        
# class Student:
#     def display(self):
#         print("Helloo")
# s1 = Student()
# s1.display()      

# class Student:
#     def display(self,name,age):
#         self.name = name
#         self.age = age

#         print("Name:",self.name)
#         print("Age",self.age)
# s2 = Student()
# s2.display("Gayatri",21)        
# s1 = Student()
# s1.display("Madhuri",20)          

# class Student:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#     def display(self):
#         print("Name:",self.name)
#         print("Age",self.age)
# s1 = Student("Gayuu",21)
# s1.display()

# class Employee:
#     def __init__(self,eno,ename,age):
#         self.eno = eno
#         self.ename = ename
#         self.age = age

#     def get_name(self):
#         return self.ename
    
#     def set_name(self,ename):
#         self.ename = ename

#     def display(self):
#         print("Emp No:",self.eno)
#         print("Emp Name:",self.ename)
#         print("Age :",self.age)
# e1=Employee(101,"Gayuuuuuu",21)
# print("Old Name:",e1.get_name())
# e1.set_name("Gayatrii")
# e1.display()            

# for i in range(1, 6):
#     if i == 3:
#         continue
#     print(i)

# for i in range(5):
#     pass   
# print(i)

# class Bank:
#     def __init__(self,balance):
#         self.__balance = balance
#     def deposit(self,amount):
#         self.__balance += amount    
#     # def show_balance(self):
#     #     print(self.__balance)
#     def withdrawal(self,amount1):
#         self.__balance -= amount1
#     def show_balance(self):
#             print(self.__balance)    
# b = Bank(5000)
# b.deposit(1000)
# b.withdrawal(4000)
# b.show_balance()

# class Bank:
#     def __init__(self,balance):
#          self.__balance = balance
#     def deposit(self,amount):
#          self.__balance += amount
#     def withdrawal(self,amount2):
#          self.__balance -= amount2
#     def show_balance(self):
#          print(self.__balance)
# b = Bank(10000)
# b.deposit(2000)
# b.withdrawal(6000)
# b.show_balance()                   

# class Parent:
#     def show(self):
#         print("Parent Class")
# class Child(Parent):
#     print("Welcome")
#     pass
# c= Child()
# c.show()           

# class Parent:
#     def show(self):
#         print("Hello")
# class Child(Parent):
#     def show(self):
#         print("Welcome")
#         super().show()
# c=Child()
# c.show()

# def my_decorator(func):
#     def wrapper():
#         print("Welcome")
#         func()
#         print("Thank You")
#     return wrapper
# @my_decorator
# def greet():
#     print("Hello Student")    
# greet()    

def even_numbers(n):
    for i in range(1,n+1):
        if i %2 == 0:
            yield i
for x in even_numbers(10):
    print(x)            