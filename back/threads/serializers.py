# threads/serializers.py

from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import Thread, Comment
from books.models import Book
from authors.models import Author

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'nickname', 'email')  # 필요한 필드만 선택

class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ('id', 'name', 'photo')

class BookInfoSerializer(serializers.ModelSerializer):
    author = AuthorSerializer(read_only=True)
    
    class Meta:
        model = Book
        fields = ('id', 'title', 'cover', 'author', 'publisher', 'pub_date')

class CommentSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    replies = serializers.SerializerMethodField()
    
    class Meta:
        model = Comment
        fields = ('id', 'user', 'content', 'is_deleted', 'created_at', 'updated_at', 'parent', 'replies')
        read_only_fields = ('is_deleted',)
    
    def get_replies(self, obj):
        if obj.replies.exists():
            return CommentSerializer(obj.replies.all(), many=True).data
        return []

class ThreadSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    book = BookInfoSerializer(read_only=True)
    comments = serializers.SerializerMethodField()
    
    class Meta:
        model = Thread
        fields = '__all__'
    
    def get_comments(self, obj):
        # 최상위 댓글만 가져오기 (parent가 None인 댓글)
        top_level_comments = obj.comments.filter(parent=None)
        return CommentSerializer(top_level_comments, many=True).data

class ThreadCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Thread
        fields = ('book', 'title', 'content')

class CommentCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ('content', 'parent')
