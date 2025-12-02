 #1. Car klassi yaratilsin: model va yil qabul qilsin, ma’lumot chiqaruvchi metod yozilsin
class car : 
    def __init__(self, model,year):
        self.model=model
        self.year=year

    def __str__(self):
        return f"moshina {self.model}, nomi {self.year},shu yili ishlab" 
    
car1=car("Bmw","i8")
print(car1)
print(car1.model)
print(car1.year)

# 2. Student klassi: ism va yosh qabul qilsin, obyekt qiymatlarini chiqaring.
# class Student:
#     def __init__(self,ism,yosh):
#         self.ism=ism
#         self.yosh=yosh
# student1=Student("Dinislom",15)
# print(student1.ism)
# print(student1.yosh)
# 3. Rectangle klassi: uzunlik va kenglik olsin, area() maydonni qaytarsin.
# class Rectangle:
#     def __init__(self,uzunlik,kenglik):
#         self.uzunlik=uzunlik
#         self.kenglik=kenglik

#     def area(self):
#         return self.uzunlik*self.kenglik
    
# maydon1=Rectangle(15,25)
# print(maydon1.area())
# 4. Phone klassi: model va xotira qabul qilsin, konstruktor “Telefon yaratildi” deb chiqarsin.
# class Phone:
#     def __init__(self,model,xotira):
#         self.model=model
#         self.xotira=xotira

#     def __str__(self):
#         return f"Modeli {self.model}, xotirasi {self.xotira}ga ega telefon yaratildi"
    
# phone1=Phone("Iphone","1tb")
# print(phone1)
# 5. BankAccount klassi: balans olsin, construktor “Hisob ochildi” deb chiqarsin.
# class Bankaccount:
#     def __init__(self,owner,balance):
#         self.owner=owner
#         self.balance=balance
#     def __str__(self):
#         return f"{self.owner} siz uchun hisob ochildi. Sizning balansigiz {self.balance}"
    
# owner1=Bankaccount("Dinislom",350000)
# print(owner1)
# 6. Store klassi: class atributi tax=12, obyekt atributlari nomi va mahsulotlar soni.
# class Store:
#     tax=12
#     def __init__(self,nomi,soni):
#         self.nomi=nomi
#         self.soni=soni
#     def hisob(self):
#         return self.tax*self.soni
    
# oluvchi1=Store("stich",25)
# print(oluvchi1.nomi)
# print(oluvchi1.hisob())
# 7. School klassi: class atributi country='Uzbekistan', obyekt atributlari nomi va o‘quvchilar soni.
# class School:
#     country="Uzbekistan"
#     def __init__(self,nomi,oquvchilar_soni):
#         self.nomi=nomi
#         self.oquvchilar_soni=oquvchilar_soni

#     def __str__(self):
#         return f"{self.country}da joylashgan {self.nomi}da {self.oquvchilar_soni} nafar oquvchi oqiydi."
    
# maktab1=School("54-Maktab",1000)
# print(maktab1)
# 8. Worker klassi: class atributi company, obyekt atributlari ism va lavozim.
# class Worker:
#     company="Google"
#     def __init__(self,ism,lavozim):
#         self.ism=ism
#         self.lavozim=lavozim
#     def __str__(self):
#         return f"Mening ismim {self.ism} {self.company} da {self.lavozim} bolib ishlayman"
# worker1=Worker("Dinislom","microsoft dasturchi")
# print(worker1)
# 9. Car klassi: class atributi count=0, har yangi obyekt countni +1 qilsin.

# 10. University klassi: class atributi max_students=1000, obyekt atributlari talaba nomi va yo‘nalishi.
# class University:
#     max_student=1000
#     def __init__(self,nomi,yonalishi):
#         self.nomi=nomi
#         self.yonalishi=yonalishi

#     def __str__(self):
#         return f"Maxsimum talaba soni {self.max_student},Universitetet nomi {self.nomi}, yonalishi {self.yonalishi}"
# talaba1=University("TATU","Suniy intelekt")
# print(talaba1)        
# 11. MathOp klassi: multiply(a, b=1) metodi yozilsin.
# class Math:
#     def __init__(self,a,b=5):
#         self.a=a
#         self.b=b
#     def n(self):
#         return self.a+self.b
# son1=Math(45)
# print(son1.n())
# 12. Employee klassi: update_salary(percent=10) metodi bo‘lsin.
# class Employee:
#     def __init__(self,maosh,update=10):
#         self.maosh=maosh
#         self.update=update
#     def update_salary(self):
#         return f"oldingi maoshi {self.maosh}, hozirgi maoshi {self.update+self.maosh}" 
# employee1=Employee(10,5)
# print(employee1.update_salary())
# 13. User klassi: ban(reason='unknown') metodi bo‘lsin.
# class User:
#     def __init__(self,reason="unknown"):
#         self.reaason=reason

#     def ban(self):
#         return f"Ban berishimga sabab {self.reaason}"
# user1=User()
# print(user1.ban())