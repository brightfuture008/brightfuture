from django.db import models

# Create your models here.

class Students(models.Model):
  fullname = models.CharField(max_length=100)
  email = models.EmailField(unique=True)
  phone = models.CharField(max_length=15, unique=True)
  address = models.TextField()
  created_at = models.DateTimeField(auto_now_add=True)
  Courses = models.ManyToManyField('Courses', related_name='enrolled_students')

  def __str__(self):
    return self.fullname
  
class Courses(models.Model):
    course_picture = models.ImageField(upload_to='course_pictures/')
    course_title = models.CharField(max_length=200)
    course_id = models.CharField(max_length=50, unique=True)
    course_description = models.TextField()
    course_duration = models.IntegerField(help_text="Duration in monthes")
    course_cost = models.IntegerField(help_text="Cost in Tshs")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.course_title