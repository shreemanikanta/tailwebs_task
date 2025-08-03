from django.shortcuts import render, redirect
from portal.models import Teacher, Student, Record, AuditLog
from portal.utils import create_salted_password
from django.contrib import messages
from portal.messages import (REGISTERATION_SUCCESS, 
                             USERNAME_EXISTS, 
                             INVALID_CREDENTIALS, 
                             NEW_RECORD_CREATED, 
                             STUDENT_NAME_SUBJECT_REQUIRED, 
                             MARKS_VALIDATION,
                             MARKS_UPDATED,
                             RECORD_NOT_FOUND,
                             RECORD_DELETED)
from portal.utils import verify_password, calculate_new_marks, generate_session_token, verify_token
from django.conf import settings
from django.http import HttpResponseRedirect

# Create your views here.
def register(request):
    """
    Handles teacher registration
    """
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if Teacher.objects.filter(username=username).exists():
            messages.error(request, USERNAME_EXISTS)
            return render(request, 'portal/register.html')

        salt, hashed_password = create_salted_password(password)
        Teacher.objects.create(
            username=username,
            salt=salt,
            hashed_password=hashed_password
        )
        messages.success(request, REGISTERATION_SUCCESS)
        return redirect('/login')

    return render(request, 'portal/register.html')


def login(request):
    """
    Handles teacher login
    """
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            teacher = Teacher.objects.get(username=username)
        except Teacher.DoesNotExist:
            messages.error(request, INVALID_CREDENTIALS)
            return render(request, 'portal/login.html')

        # Verifying password using salt
        if verify_password(teacher.salt, password, teacher.hashed_password):
            token = generate_session_token(teacher.id, settings.SECRET_KEY)
            print(token)

            response = HttpResponseRedirect('/home/')
            print(response)
            response.set_cookie(
                key='session_token',
                value=token,
                httponly=True,
                secure=False, 
                samesite='Lax',
                max_age=60 * 60 * 24 ,
                path='/'
            )
            messages.success(request, f"Welcome, {teacher.username}")
            return response
        else:
            messages.error(request, INVALID_CREDENTIALS)

    return render(request, 'portal/login.html')

def home_view(request):
    """
    Handles the home view for teachers, displaying records and handling CRUD operations
    """
    token = request.COOKIES.get('session_token')
    teacher_id = verify_token(token, settings.SECRET_KEY)

    if not teacher_id:
        return redirect('login')
    records = Record.objects.filter(teacher_id=teacher_id).select_related('student')

    if request.method == 'POST':
        action = request.POST.get('action', '').strip()

        #Handling deletion of record
        if action == 'delete':
            record_id = request.POST.get('record_id')
            try:
                record = Record.objects.get(id=record_id, teacher_id=teacher_id)
                record.delete()
                messages.success(request, RECORD_DELETED)
            except Record.DoesNotExist:
                messages.error(request, RECORD_NOT_FOUND)
            return redirect('home')
        
        #Handling create or update
        student_name = request.POST.get('name', '').strip()
        subject = request.POST.get('subject', '').strip()
        marks = int(request.POST.get('marks', 0))

        # Validating input
        if not student_name or not subject:
            messages.error(request, STUDENT_NAME_SUBJECT_REQUIRED)
            return redirect('home')

        # Validating marks
        if marks < 0 or marks > 100:
            messages.error(request, MARKS_VALIDATION)
            return redirect('home')

        student, _ = Student.objects.get_or_create(name=student_name)

        record = Record.objects.filter(student=student, subject=subject, teacher_id=teacher_id).first()

        # If record exists, update it or create a new  record
        if record:
            new_total = calculate_new_marks(record.marks, marks)
            if new_total > 100:
                messages.error(request, MARKS_VALIDATION)
            else:
                AuditLog.objects.create(
                    teacher_id=teacher_id,
                    student=student,
                    subject=subject,
                    old_marks=record.marks,
                    new_marks=new_total
                )
                record.marks = new_total
                record.save()
                messages.success(request, MARKS_UPDATED)
        else:
            Record.objects.create(
                student=student,
                subject=subject,
                marks=marks,
                teacher_id=teacher_id
            )
            messages.success(request, NEW_RECORD_CREATED)

        return redirect('home')

    return render(request, 'portal/home.html', {'records': records})