from rest_framework import serializers 
from .models import Book, Category
from authors.serializers import AuthorSerializer


# book의 전체 필드를 직렬화 하는 클래스
class BookSerializer(serializers.ModelSerializer):
    author = AuthorSerializer(read_only=True)
    
    class Meta:
        model = Book
        fields = '__all__'

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']