from django.shortcuts import render, redirect
from .models import Student, Teacher, Course, Enrollment
from .forms import StudentForm, TeacherForm, CourseForm, EnrollmentForm

def dashboard(request):
    student_count = Student.objects.count()
    teacher_count = Teacher.objects.count()
    course_count = Course.objects.count()
    context = {
        'student_count': student_count,
        'teacher_count': teacher_count,
        'course_count': course_count,
    }
    return render(request, 'management/dashboard.html', context)

def student_list(request):
    students = Student.objects.all()
    return render(request, 'management/student_list.html', {'students': students})

def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'management/student_form.html', {'form': form})

def teacher_list(request):
    teachers = Teacher.objects.all()
    return render(request, 'management/teacher_list.html', {'teachers': teachers})

def teacher_create(request):
    if request.method == 'POST':
        form = TeacherForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('teacher_list')
    else:
        form = TeacherForm()
    return render(request, 'management/teacher_form.html', {'form': form})

def course_list(request):
    courses = Course.objects.all()
    return render(request, 'management/course_list.html', {'courses': courses})

def course_create(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('course_list')
    else:
        form = CourseForm()
    return render(request, 'management/course_form.html', {'form': form})

def enrollment_list(request):
    enrollments = Enrollment.objects.all()
    return render(request, 'management/enrollment_list.html', {'enrollments': enrollments})

def enrollment_create(request):
    if request.method == 'POST':
        form = EnrollmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('enrollment_list')
    else:
        form = EnrollmentForm()
    return render(request, 'management/enrollment_form.html', {'form': form})
