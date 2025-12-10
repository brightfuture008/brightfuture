
from django.urls import path
from . import views

app_name = 'applications'

urlpatterns = [
    path('', views.home, name='home'),
    path('student_list/', views.student_list, name='student_list'),
    path('course_list/', views.course_list, name='course_list'),
    path('add_student/', views.add_student, name='add_student'),
    path('add_course/', views.add_course, name='add_course'),
    path('student_detail/<int:student_id>/', views.student_detail, name='student_detail'),
    path('course_detail/<int:course_id>/', views.course_detail, name='course_detail'),
    path('enroll_student/<int:student_id>/', views.enroll_student, name='enroll_student'),

]