# threads/serializers.py

from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import Thread

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'nickname', 'email')  # 필요한 필드만 선택

class ThreadSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Thread
        fields = '__all__'
