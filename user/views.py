from itertools import product

from django.shortcuts import render
from rest_framework import viewsets
from .models import UserMdoel
from .serializer import UserSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
# Create your views here.

@api_view(['GET'])
def users_listview(request):
    users = UserMdoel.objects.all()
    serializer = UserSerializer(users,many=True)
    return Response(serializer.data)

@api_view(['POST'])
def users_create(request):
    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response({"message": "User Create Error"})

@api_view(['GET'])
def users_detail(request,pk):
    user = UserMdoel.objects.get(pk=pk)
    serializer = UserSerializer(user)
    return Response(serializer.data)

@api_view(['PUT'])
def users_update(request,pk):
    user = UserMdoel.objects.get(pk=pk)
    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response({'errors'})



@api_view(['DELETE'])
def users_delete(request,pk):
    user = UserMdoel.objects.get(pk=pk)
    user.delete()
    return Response({'message': 'User deleted'})

@api_view(['PATCH'])
def users_patch(request,pk):
    user = UserMdoel.objects.get(pk=pk)
    serializer = UserSerializer(user, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response({'errors': serializer.errors})