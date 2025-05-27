from rest_framework import serializers
from .models import Author, AuthorLike

class AuthorSerializer(serializers.ModelSerializer):
    book_count = serializers.ReadOnlyField()
    avg_rating = serializers.ReadOnlyField()
    author_photo = serializers.CharField(source='photo', read_only=True)
    author_info = serializers.CharField(source='info', read_only=True)

    class Meta:
        model = Author
        fields = ['id', 'name', 'author_photo', 'author_info', 'book_count', 'avg_rating']

class AuthorDetailSerializer(serializers.ModelSerializer):
    book_count = serializers.ReadOnlyField()
    avg_rating = serializers.ReadOnlyField()
    author_photo = serializers.CharField(source='photo', read_only=True)
    author_info = serializers.CharField(source='info', read_only=True)
    books = serializers.SerializerMethodField()

    class Meta:
        model = Author
        fields = ['id', 'name', 'author_photo', 'author_info', 'book_count', 'avg_rating', 'books']

    def get_books(self, obj):
        from books.serializers import BookSerializer
        books = obj.book_set.all()[:10]  # 최대 10권만 반환
        return BookSerializer(books, many=True).data

class AuthorLikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = AuthorLike
        fields = ['id', 'user', 'author', 'created_at']