from django.contrib import admin
from .models import (
    Dla_Student,
    Dla_Rabochih,
    Obr_svaz,
    Sertifikat,
    Student,
    Kurs,
    Rabochie,
    Category,
)

# Жөнөкөй моделдерди түз каттоо
admin.site.register(Dla_Student)
admin.site.register(Dla_Rabochih)
admin.site.register(Obr_svaz)

# Sertifikat
# @admin.register(Sertifikat)
# class SertifikatAdmin(admin.ModelAdmin):
#     list_display = ('id', 'name', 'title', 'desk', 'img',)
@admin.register(Sertifikat)
class SertifikatAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'desk', 'img')

# Student
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'surname', 'age', 'study_start', 'study_end', 'course')
    search_fields = ('name', 'surname')

# Kurs
@admin.register(Kurs)
class KursAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

# Rabochie
@admin.register(Rabochie)
class RabochieAdmin(admin.ModelAdmin):
    list_display = ['name', 'surname', 'age', 'job', 'start_date', 'salary']
    list_filter = ['job']
    search_fields = ['name', 'surname']

# Category
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')













# from django.contrib import admin
# from .models import *
#
# from django.contrib import admin
# from .models import Dla_Student, Dla_Rabochih, Obr_svaz
# from figma_list.models import Kurs
# from .models import Student, Kurs
#
#
# admin.site.register(Dla_Student)
# admin.site.register(Dla_Rabochih)
# admin.site.register(Obr_svaz)

#
# @admin.register(Kurs)
# class KursAdmin(admin.ModelAdmin):
#     model = Kurs

# @admin.register(Sertifikat)
# class SertifikatAdmin(admin.ModelAdmin):
#     model = Sertifikat

# @admin.register(Student)
# class StudentAdmin(admin.ModelAdmin):
#     list_display = ("id", "name", "surname", "age", "study_start", "study_end",)
#     # list_filter = ("kurs", "study_start")
#     search_fields = ("name", "surname")



#
# @admin.register(Student)
# class StudentAdmin(admin.ModelAdmin):
#     list_display = ('name', 'surname', 'age', 'study_start', 'study_end', 'course')
#     search_fields = ('name', 'surname')

# @admin.register(Kurs)
# class KursAdmin(admin.ModelAdmin):
#     list_display = ('name',)
# class Kurs(models.Model):
#     name = models.CharField(max_length=50)
#
#     def str(self):
#         return self.name
#
#
# @admin.register(Rabochie)
# class RabochieAdmin(admin.ModelAdmin):
#     list_display = ['name', 'surname', 'age', 'job', 'start_date', 'salary']
#     list_filter = ['job']
#     search_fields = ['name', 'surname']
#
# @admin.register(Category)
# class CategoryAdmin(admin.ModelAdmin):
#     model = Category








# @admin.register(Student)
# class StudentAdmin(admin.ModelAdmin):
#     list_display = ('name', 'surname', 'age', 'study_start', 'study_end', 'course')
#     search_fields = ('name', 'surname')

# @admin.register(Kurs)
# class KursAdmin(admin.ModelAdmin):
#     list_display = ('name',)






