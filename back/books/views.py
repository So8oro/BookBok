from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import BookSerializer, CategorySerializer, BookDetailSerializer
from .models import Book, Category

# Create your views here.

# 카테고리가 있는 경우, 해당 카테고리만 필터링
@api_view(['GET'])
def book_list(request):
    category_id = request.GET.get('category')
    if category_id:
        books = Book.objects.filter(category__id=category_id)
    else:
        books = Book.objects.all()
    serializer = BookSerializer(books, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def category_list(request):
    categories = Category.objects.all()
    serializer = CategorySerializer(categories, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def book_detail(request, pk):
    try:
        book = Book.objects.select_related('author').get(pk=pk)
    except Book.DoesNotExist:
        return Response({'error': 'Book not found'}, status=status.HTTP_404_NOT_FOUND)

    serializer = BookDetailSerializer(book)
    return Response(serializer.data)