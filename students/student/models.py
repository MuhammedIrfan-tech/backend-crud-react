from django.db import models

# Create your models here.

class StudentData(models.Model):
    name=models.CharField()
    age=models.IntegerField()
    email=models.EmailField()

    def __str__(self):
        return f'{self.name}'