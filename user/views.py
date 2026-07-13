from django.shortcuts import render
from rest_framework import viewsets
from .models import UserMdoel
from .serializer import UserSerializer
# Create your views here.

class USerView(viewsets.ModelViewSet):
    queryset=UserMdoel.objects.all()
    serializer_class=UserSerializer
