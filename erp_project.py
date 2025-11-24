class Student:
    def __init__(self, name, phone, age, email):
        self.name = name
        self.phone = phone
        self.age = age
        self.email = email

    def info(self):
        return f"{self.name} | {self.phone} | {self.age} | {self.email}"


class PremiumStudent(Student):  # Vorislik
    def info(self):             # Polimorfizm
        return f" PREMIUM: {self.name} | {self.phone} | {self.email}"


class OnlineStudent(Student):   # Vorislik
    def info(self):             # Polimorfizm
        return f" ONLINE: {self.name} | {self.phone}"


class Group:
    def __init__(self, title, profession):
        self.title = title
        self.profession = profession
        self.students = []

    def add_student(self):
        print("\n--- Talaba turi ---")
        print("1. Oddiy talaba")
        print("2. Premium talaba")
        print("3. Online talaba")
        tanlov = input("Tanlang: ")

        name = input("Talaba ismi: ")
        phone = input("Telefon: ")
        age = input("Yoshi: ")
        email = input("Email: ")

        if tanlov == "1":
            student = Student(name, phone, age, email)
        elif tanlov == "2":
            student = PremiumStudent(name, phone, age, email)
        elif tanlov == "3":
            student = OnlineStudent(name, phone, age, email)
        else:
            print("Noto‘g‘ri tanlov! Oddiy talaba qo‘shildi.")
            student = Student(name, phone, age, email)

        self.students.append(student)

    def view_students(self):
        print("\n Talabalar ro‘yxati:")
        for i, student in enumerate(self.students, 1):
            print(f"{i}. {student.info()}")

    def delete_student(self):
        self.view_students()
        index = int(input("\nO‘chiriladigan talaba raqami: "))
        self.students.pop(index - 1)
        print(" Talaba o‘chirildi.")

    def edit_student(self):
        self.view_students()
        index = int(input("\nTahrirlanadigan talaba raqami: "))
        s = self.students[index - 1]

        s.name = input("Yangi ism: ")
        s.phone = input("Yangi telefon: ")
        s.age = input("Yangi yosh: ")
        s.email = input("Yangi email: ")
        print("✔ Talaba yangilandi.")


class OTM:
    def __init__(self, title):
        self.title = title
        self.groups = []

    def add_group(self):
        title = input("Guruh nomi: ")
        profession = input("Yo‘nalish: ")
        group = Group(title, profession)
        self.groups.append(group)

    def view_groups(self):
        print("\n Guruhlar:")
        for i, g in enumerate(self.groups, 1):
            print(f"{i}. {g.title} | {g.profession}")

    def edit_otm(self):
        self.title = input("Yangi OTM nomi: ")
        print("✔ OTM nomi o‘zgardi.")

    def edit_group(self):
        self.view_groups()
        index = int(input("\nTahrirlanadigan guruh: "))
        group = self.groups[index - 1]

        group.title = input("Yangi guruh nomi: ")
        group.profession = input("Yangi yo‘nalish: ")
        print("✔ Guruh yangilandi.")


class ERP:
    def __init__(self):
        self.title = "ERP"
        self.otms = []

    def add_otm(self):
        name = input("\nOTM nomi: ")
        otm = OTM(name)
        self.otms.append(otm)

    def view_otms(self):
        print("\n OTMlar:")
        for i, o in enumerate(self.otms, 1):
            print(f"{i}. {o.title}")



def group_manager(group: Group):
    while True:
        print("\n--- GROUP MENU ---")
        kod = input(
            "1. Talaba qo‘shish\n"
            "2. Talabalarni ko‘rish\n"
            "3. Talabani o‘chirish\n"
            "4. Talabani tahrirlash\n"
            "5. Ortga qaytish\nTanlang: "
        )
        if kod == "1":
            group.add_student()
        elif kod == "2":
            group.view_students()
        elif kod == "3":
            group.delete_student()
        elif kod == "4":
            group.edit_student()
        elif kod == "5":
            break
        else:
            print(" Noto‘g‘ri tanlov!")


def otm_manager(otm: OTM):
    while True:
        print("\n--- OTM MENU ---")
        kod = input(
            "1. Guruh qo‘shish\n"
            "2. Guruhlarni ko‘rish\n"
            "3. Guruhni tahrirlash\n"
            "4. OTM nomini o‘zgartirish\n"
            "5. Guruhni ochish\n"
            "6. Ortga qaytish\nTanlang: "
        )

        if kod == "1":
            otm.add_group()
        elif kod == "2":
            otm.view_groups()
        elif kod == "3":
            otm.edit_group()
        elif kod == "4":
            otm.edit_otm()
        elif kod == "5":
            otm.view_groups()
            index = int(input("Guruh ID: "))
            group_manager(otm.groups[index - 1])
        elif kod == "6":
            break
        else:
            print(" Noto‘g‘ri tanlov!")


def erp_manager(erp: ERP):
    while True:
        print("\n====== ERP SYSTEM ======")
        kod = input(
            "1. OTM qo‘shish\n"
            "2. OTMlar ro‘yxati\n"
            "3. OTMni ochish\n"
            "4. Chiqish\nTanlang: "
        )

        if kod == "1":
            erp.add_otm()
        elif kod == "2":
            erp.view_otms()
        elif kod == "3":
            erp.view_otms()
            index = int(input("OTM ID tanlang: "))
            otm_manager(erp.otms[index - 1])
        elif kod == "4":
            print("\n Chiqildi.")
            break
        else:
            print(" Noto‘g‘ri tanlov!")


# DASTURNI ISHLATISH
erp = ERP()
erp_manager(erp)
