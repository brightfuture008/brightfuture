from django.shortcuts import render, redirect
from .models import Students, Courses
from .forms import StudentForm, CourseForm

app_name = 'applications'

# Create your views here.

def home(request):
  return render(request, 'applications/home.html')

def student_list(request):
  students = Students.objects.all()
  return render(request, 'applications/student_list.html', {'students': students})

def course_list(request):
  courses = Courses.objects.all()
  return render(request, 'applications/course_list.html', {'courses': courses})

def add_student(request):
  if request.method == 'POST':
    form = StudentForm(request.POST)
    if form.is_valid():
      form.save()
      return redirect('student_list')
  else:
    form = StudentForm()
  return render(request, 'applications/add_student.html', {'form': form})

def add_course(request):
  if request.method == 'POST':
    form = CourseForm(request.POST)
    if form.is_valid():
      form.save()
      return redirect('course_list')
  else:
    form = CourseForm()
  return render(request, 'applications/add_course.html', {'form': form})

def student_detail(request, student_id):
  student = Students.objects.get(id=student_id)
  return render(request, 'applications/student_detail.html', {'student': student})

def course_detail(request, course_id):
  course = Courses.objects.get(id=course_id)
  return render(request, 'applications/course_detail.html', {'course': course})

def enroll_student(request, student_id):
  student = Students.objects.get(id=student_id)
  if request.method == 'POST':
    form = StudentForm(request.POST, instance=student)
    if form.is_valid():
      form.save()
      return redirect('student_detail', student_id=student.id)
  else:
    form = StudentForm(instance=student)
  return render(request, 'applications/enroll_student.html', {'form': form, 'student': student})




