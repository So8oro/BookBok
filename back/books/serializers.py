from rest_framework import serializers 
from .models import Book, Category
from authors.serializers import AuthorSerializer


# book의 전체 필드를 직렬화 하는 클래스
class BookSerializer(serializers.ModelSerializer):
    author = AuthorSerializer(read_only=True)
    
    class Meta:
        model = Book
        fields = '__all__'

class BookDetailSerializer(serializers.ModelSerializer):
    author = AuthorSerializer(read_only=True)
    threads = serializers.SerializerMethodField()
    
    class Meta:
        model = Book
        fields = '__all__'
    
    def get_threads(self, obj):
        from threads.serializers import ThreadSerializer
        threads = obj.thread_set.select_related('user').order_by('-created_at')
        return ThreadSerializer(threads, many=True).data

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']