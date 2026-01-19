class Student:
    def __init__(self, student_id, name, age):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.subjects = {}
        self.active = True

    def add_subject(self, subject):
        self.subjects[subject.name] = None

    def set_grade(self, subject_name, grade):
        if subject_name in self.subjects:
            self.subjects[subject_name] = grade

    def average(self):
        grades = [g for g in self.subjects.values() if g is not None]
        if not grades:
            return 0
        return sum(grades) / len(grades)

    def info(self):
        return f"{self.student_id} | {self.name} | {self.age} yosh | O‘rtacha: {self.average():.2f}"


class Teacher:
    def __init__(self, teacher_id, name):
        self.teacher_id = teacher_id
        self.name = name
        self.subjects = []

    def add_subject(self, subject):
        self.subjects.append(subject)


class Subject:
    def __init__(self, name):
        self.name = name


class University:
    def __init__(self):
        self.students = {}
        self.teachers = {}
        self.subjects = {}

    # ---------- STUDENT ----------
    def add_student(self, student):
        self.students[student.student_id] = student
        print("Talaba qo‘shildi")

    def remove_student(self, student_id):
        if student_id in self.students:
            del self.students[student_id]
            print("Talaba o‘chirildi")

    def show_students(self):
        if not self.students:
            print("Talabalar yo‘q")
        for s in self.students.values():
            print(s.info())

    # ---------- TEACHER ----------
    def add_teacher(self, teacher):
        self.teachers[teacher.teacher_id] = teacher
        print("O‘qituvchi qo‘shildi")

    def show_teachers(self):
        for t in self.teachers.values():
            print(t.teacher_id, t.name)

    # ---------- SUBJECT ----------
    def add_subject(self, subject):
        self.subjects[subject.name] = subject
        print("Fan qo‘shildi")

    def show_subjects(self):
        for s in self.subjects.values():
            print(s.name)

    # ---------- ENROLL ----------
    def enroll_student(self, student_id, subject_name):
        if student_id in self.students and subject_name in self.subjects:
            self.students[student_id].add_subject(self.subjects[subject_name])
            print("Talaba fanga yozildi")

    # ---------- GRADES ----------
    def set_grade(self, student_id, subject_name, grade):
        if student_id in self.students:
            self.students[student_id].set_grade(subject_name, grade)
            print("Baho qo‘yildi")

    # ---------- REPORT ----------
    def full_report(self):
        print("\n--- UNIVERSITET HISOBOTI ---")
        print("Talabalar soni:", len(self.students))
        print("O‘qituvchilar soni:", len(self.teachers))
        print("Fanlar soni:", len(self.subjects))
        print("---------------------------")


# ================== MAIN MENU ==================

uni = University()

while True:
    print("\n===== UNIVERSITET TIZIMI =====")
    print("1. Talaba qo‘shish")
    print("2. Talabalarni ko‘rish")
    print("3. O‘qituvchi qo‘shish")
    print("4. Fan qo‘shish")
    print("5. Talabani fanga yozish")
    print("6. Baho qo‘yish")
    print("7. Hisobot")
    print("0. Chiqish")

    choice = input("Tanlang: ")

    if choice == "1":
        sid = input("Talaba ID: ")
        name = input("Ism: ")
        age = int(input("Yosh: "))
        uni.add_student(Student(sid, name, age))

    elif choice == "2":
        uni.show_students()

    elif choice == "3":
        tid = input("O‘qituvchi ID: ")
        name = input("Ism: ")
        uni.add_teacher(Teacher(tid, name))

    elif choice == "4":
        name = input("Fan nomi: ")
        uni.add_subject(Subject(name))

    elif choice == "5":
        sid = input("Talaba ID: ")
        subject = input("Fan nomi: ")
        uni.enroll_student(sid, subject)

    elif choice == "6":
        sid = input("Talaba ID: ")
        subject = input("Fan nomi: ")
        grade = int(input("Baho (0-100): "))
        uni.set_grade(sid, subject, grade)

    elif choice == "7":
        uni.full_report()

    elif choice == "0":
        print("Dastur tugadi")
        break

    else:
        print("Xato tanlov")
