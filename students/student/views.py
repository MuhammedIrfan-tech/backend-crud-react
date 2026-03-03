from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .models import StudentData
from .serializer import StudentSerializer
class StudentAPI(ModelViewSet):
    queryset=StudentData.objects.all()
    serializer_class=StudentSerializer
    
    
