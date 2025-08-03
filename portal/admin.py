from django.contrib import admin
from portal.models import Teacher, Student, Record, AuditLog

# Register your models here.
@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('username', 'salt', 'hashed_password')

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Record)
class RecordAdmin(admin.ModelAdmin):
    list_display = ('teacher', 'student', 'subject', 'marks')

    
