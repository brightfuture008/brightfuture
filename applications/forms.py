from django import forms
from .models import Students, Courses

class StudentForm(forms.ModelForm):
    class Meta:
        model = Students
        fields = ['fullname', 'email', 'phone', 'address', 'Courses']
        widgets = {
            'Courses': forms.CheckboxSelectMultiple(),
        }

class CourseForm(forms.ModelForm):
    class Meta:
        model = Courses
        fields = '__all__'
        widgets = {
            'enrolled_students': forms.CheckboxSelectMultiple(),
        }

