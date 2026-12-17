
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import login
from django.contrib.auth.forms import AuthenticationForm
from django.db.models import Avg, Count, Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import StudentForm
from .models import Student


def admin_login(request):
    if request.user.is_authenticated:
        return redirect('student_list')

    form = AuthenticationForm(request, data=request.POST or None)
    form.fields['username'].widget.attrs.update({
        'class': 'form-control',
        'placeholder': 'Enter admin username',
        'autocomplete': 'username',
    })
    form.fields['password'].widget.attrs.update({
        'class': 'form-control',
        'placeholder': 'Enter password',
        'autocomplete': 'current-password',
    })
    if request.method == 'POST' and form.is_valid():
        user = form.get_user()
        if not user.is_active or not user.is_staff:
            messages.error(request, 'Only active admin users can log in.')
        else:
            login(request, user)
            messages.success(request, 'Welcome, ' + user.username + '.')
            return redirect(request.GET.get('next') or 'student_list')

    return render(request, 'registration/login.html', {'form': form})


@staff_member_required(login_url='login')
def student_list(request):
    query = request.GET.get('q', '')
    students = Student.objects.all().order_by('-id')
    if query:
        students = students.filter(
            Q(student_name__icontains=query)
            | Q(roll_number__icontains=query)
        )
    dashboard_stats = Student.objects.aggregate(
        average_marks=Avg('marks'),
        departments=Count('department', distinct=True),
    )
    return render(request, 'students/student_list.html', {
        'students': students,
        'total_students': students.count(),
        'total_students_all': Student.objects.count(),
        'department_count': dashboard_stats['departments'] or 0,
        'average_marks': dashboard_stats['average_marks'] or 0,
        'recent_students': Student.objects.order_by('-id')[:5],
        'q': query,
    })


@staff_member_required(login_url='login')
def add_student(request):
    form = StudentForm(request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            messages.success(request, 'Student added successfully.')
            return redirect('student_list')
        messages.error(request, 'Please correct the errors below.')
    return render(request, 'students/add_students.html', {'form': form})


@staff_member_required(login_url='login')
def edit_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    form = StudentForm(request.POST or None, instance=student)
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully.')
            return redirect('student_list')
        messages.error(request, 'Please correct the errors below.')
    return render(request, 'students/edit_student.html', {
        'form': form,
        'student': student,
    })


@staff_member_required(login_url='login')
def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully.')
        return redirect('student_list')
    return render(request, 'students/delete_student.html', {
        'student': student,
    })
