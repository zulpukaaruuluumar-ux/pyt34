from django.db import models

class Kurs(models.Model):
    name = models.CharField(max_length=50)
    date = models.DateField(null=True, blank=True)
    data2 = models.DateField(null=True, blank=True)
    create = models.CharField(max_length=255, verbose_name='какой курс')

    def __str__(self):
        return self.name


class Sertifikat(models.Model):
    title = models.CharField(max_length=30)
    desk = models.CharField(max_length=100)
    img = models.ImageField(upload_to="img/")

    def str(self):
        return self.title


class Student(models.Model):
    name = models.CharField(max_length=20)
    surname = models.CharField(max_length=20)
    age = models.IntegerField()
    study_start = models.DateField()
    study_end = models.DateField(null=True, blank=True)
    course = models.ForeignKey(Kurs, on_delete=models.CASCADE, related_name='students', null=True, blank=True)

    def str(self):
        return f"{self.name} {self.surname}"


class Category(models.Model):
    name = models.CharField(max_length=50)

    def str(self):
        return self.name


class Rabochie(models.Model):
    name = models.CharField("Имя", max_length=50)
    surname = models.CharField("Фамилия", max_length=50)
    age = models.PositiveIntegerField("Возраст")
    job = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Кем работает")
    start_date = models.DateField("Когда начал")
    salary = models.DecimalField("Зарплата", max_digits=10, decimal_places=2)

    def str(self):
        return f"{self.name} {self.surname} — {self.job.name}"


class Dla_Student(models.Model):
    full_name = models.CharField("ФИО", max_length=150)
    phone = models.CharField("Номер телефона", max_length=20)
    email = models.EmailField("Эмаил почта")

    def str(self):
        return self.full_name


class Dla_Rabochih(models.Model):
    full_name = models.CharField("ФИО", max_length=150)
    phone = models.CharField("Номер телефона", max_length=20)
    email = models.EmailField("Эмаил почта")
    address = models.CharField(max_length=255, null=True, blank=True)
    desired_position = models.CharField("Кем хочет работать", max_length=100)
    expected_salary = models.DecimalField("Ожидаемая зарплата", max_digits=10, decimal_places=2)

    def str(self):
        return f"{self.full_name} - {self.desired_position}"


class Obr_svaz(models.Model):
    email = models.EmailField("Эмаил почта")
    phone = models.CharField("Номер телефона", max_length=20)
    address = models.CharField("Адрес", max_length=200)
    company_logo = models.ImageField("Логотип компании", upload_to='logos/')

    def str(self):
        return self.email






# from django.db import models
#
# class Kurs(models.Model):
#     name = models.CharField(max_length=20)
#     # title = models.CharField(max_length=15)
#     date = models.DateField(null=True, blank=True)
#     data2 = models.DateField(null=True, blank=True)
#     create = models.CharField(max_length=255, verbose_name='какой курс')
#
#     def __str__(self):
#         return self.name
#
# class Sertifikat(models.Model):
#     title = models.CharField(max_length=30)
#     desk = models.CharField(max_length=10)
#     img = models.ImageField(upload_to="img/")
#
#     def __str__(self):
#         return self.name
#
# class Student(models.Model):
#     name = models.CharField(max_length=20)
#     surname = models.CharField(max_length=20)
#     age = models.IntegerField()
#     study_start = models.DateField()
#     study_end = models.DateField(null=True, blank=True)
#     category = models.ForeignKey(Kurs, on_delete=models.CASCADE, null=True, blank=True)
#     course = models.ForeignKey(Kurs, on_delete=models.CASCADE, related_name='students', null=True, blank=True)
#
#     def str(self):
#         return f"{self.name} {self.surname}"
#
#     # def __str__(self):
#     #     return self.name
#
# class Rabochie(models.Model):
#     name = models.CharField("Имя", max_length=50)
#     surname = models.CharField("Фамилия", max_length=50)
#     age = models.PositiveIntegerField("Возраст")
#     job = models.ForeignKey('Category', on_delete=models.CASCADE, verbose_name="Кем работает")
#     start_date = models.DateField("Когда начал")
#     salary = models.DecimalField("Зарплата", max_digits=10, decimal_places=2)
#
#     def str(self):
#         return f"{self.name} {self.surname} — {self.job.name}"
#
#
# class Category(models.Model):
#     name = models.CharField(max_length=12)
#
# # from django.db import models
#
#
#
#
#
#
#
#
# class Dla_Student(models.Model):
#     full_name = models.CharField("ФИО", max_length=150)
#     phone = models.CharField("Номер телефона", max_length=20)
#     email = models.EmailField("Эмаил почта")
#
#     def str(self):
#         return self.full_name
#
# class Dla_Rabochih(models.Model):
#     full_name = models.CharField("ФИО", max_length=150)
#     phone = models.CharField("Номер телефона", max_length=20)
#     email = models.EmailField("Эмаил почта")
#     address = models.CharField(max_length=255, null=True, blank=True)
#     desired_position = models.CharField("Кем хочет работать", max_length=100)
#     expected_salary = models.DecimalField("Ожидаемая зарплата", max_digits=10, decimal_places=2)
#
#
#     def str(self):
#         return f"{self.full_name} - {self.desired_position}"
#
# class Obr_svaz(models.Model):
#     email = models.EmailField("Эмаил почта")
#     # social_network = models.CharField("Соц сеть", max_length=100)
#     phone = models.CharField("Номер телефона", max_length=20)
#     address = models.CharField("Адрес", max_length=200)
#     company_logo = models.ImageField("Логотип компании", upload_to='logos/')
#
#     def str(self):
#         return self.email
#
#
#
#
#
# class Kurs(models.Model):
#     name = models.CharField(max_length=50)
#
#     def str(self):
#         return self.name