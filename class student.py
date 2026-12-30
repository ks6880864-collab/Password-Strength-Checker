# class Student:
#     subject = "Python"
#     college = "ABC College"
#     year = 2026


# stu1 = Student()
# stu2 = Student()
# stu3 = Student()

# print(stu1.year, stu1.college, stu1.subject)
# print(stu2.subject, stu2.college, stu2.year)
# print(stu3.year, stu3.college, stu3.subject)








# class Student:
#     def __init__(self,name, subject, cgpa):
#         self.name = name
#         self.subject = subject
#         self.cgpa = cgpa
#         # print("This is a constructor")

# stu1 = Student("Kavita", "Python", 9.5)
# stu2 = Student("payal", "math", 9.0)

# print(stu1.name)
# print(stu2.cgpa)





# class Student:
#     def __init__(self,name, subject, cgpa):
#         self.name = name
#         self.subject = subject
#         self.cgpa = cgpa

#     def get_cgpa(self):
#         return self.cgpa

# stu1 = Student("Kavita", "Python", 9.5)
# stu2 = Student("payal", "math", 9.0)

# print(stu1.name)
# print(stu1.get_cgpa())
# print(f"{stu2.name} has cgpa = {stu2.get_cgpa()}")




# class Student:

#     def __init__(self):
#         print("This is a constructor")

#     def __init__(self,name, subject, cgpa):
#         self.name = name
#         self.subject = subject
#         self.cgpa = cgpa

#     def get_cgpa(self):
#         return self.cgpa

# stu1 = Student("Kavita", "Python", 9.5)
# stu2 = Student("payal", "math", 9.0)

# print(stu1.name)
# print(stu1.get_cgpa())
# print(f"{stu2.name} has cgpa = {stu2.get_cgpa()}")




# class Student:
        
#     def __init__(self,name, subject, cgpa):
#         self.name = name
#         self.subject = subject
#         self.cgpa = cgpa


#     def __init__(self):
#             print("This is a constructor")


#     def get_cgpa(self):
#         return self.cgpa

# stu1 = Student("Kavita", "Python", 9.5)
# stu2 = Student("payal", "math", 9.0)

# print(stu1.name)
# print(stu1.get_cgpa())
# print(f"{stu2.name} has cgpa = {stu2.get_cgpa()}")



# class Student:
#     college = "Mlsu" #class attribute
#     PI = 3.14 

#     def __init__ (self, name, cgpa):
#         self.name = name #instance attribute
#         self.cgpa = cgpa
#         self.PI = 3.14159 
# stu1 = Student("Rahul", 7.9)

# # print(Student.name) #errorbecause name is instance attribute and not class attribute
# print(Student.college) #this is class attribute
# print(stu1.name) #this is instance attribute
# print(stu1.college) #this is class attribute but we can access it through instance also
# print(Student.PI) #this is class name call class attribute
# print(stu1.PI) #this is instance attribute and it will override the class attribute....... priority is given to instance attribute over class attribute if both have same name






# class Laptop:
#     storage = "SSD"

#     def __init__ (self, brand, RAM):
#         self.brand = brand
#         self.RAM = RAM

#     def get_info(self):
#         print(f"{self.brand} laptop has {self.RAM} and {self.storage} type.")


# l1 = Laptop("Dell", "128gb")

# l1.get_info()





# class Laptop:
#     storage = "SSD"

#     def __init__ (self, brand, RAM):
#         self.brand = brand
#         self.RAM = RAM

#     @classmethod
#     def get_storage(cls): # class method
#         print(f"Storage type is {cls.storage}")


#     def get_info(self): #instance method
#         print(f"{self.brand} laptop has {self.RAM} and {self.storage} type.")


# l1 = Laptop("Dell", "128gb")

# l1.get_info()

# Laptop.get_storage() #class method can be called by class name also

# l1.get_storage() #class method can be called by object also 





class Laptop:
    storage = "SSD"

    def __init__ (self, brand, RAM):
        self.brand = brand
        self.RAM = RAM

    @classmethod
    def get_storage(cls): # class method
        print(f"Storage type is {cls.storage}")

    @staticmethod
    def discount(price, discount): # static method
        final_price = price - (price * discount / 100)
        print(f"Final Discounted price is : {final_price}")


    def get_info(self): #instance method
        print(f"{self.brand} laptop has {self.RAM} and {self.storage} type.")


l1 = Laptop("Dell", "128gb")

l1.get_info()

Laptop.get_storage() #class method can be called by class name also

l1.get_storage() #class method can be called by object also 
l1.discount(500000, 10) # static method can be called by object also