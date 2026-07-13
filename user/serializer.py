from rest_framework import serializers
from .models import UserMdoel

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=UserMdoel
        fields=['id','first_name','last_name','age','email','created_at']
        read_only_field=['id','created_at']