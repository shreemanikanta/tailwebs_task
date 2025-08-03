from django.db import models

# Create your models here.
class Teacher(models.Model):
    username = models.CharField(max_length=50, unique=True)
    salt = models.CharField(max_length=64)
    hashed_password = models.CharField(max_length=64)

    def __str__(self):
        return self.username


class Student(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Record(models.Model):
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True)
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)
    marks = models.PositiveIntegerField()

    class Meta:
        unique_together = ('student', 'subject')

class AuditLog(models.Model):
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True)
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)
    old_marks = models.IntegerField()
    new_marks = models.IntegerField()
    timestamp = models.DateTimeField(auto_now_add=True)


