from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import BookSerializer, CategorySerializer, BookDetailSerializer
from .models import Book, Category
from django.db.models import Q

# Create your views here.

# 카테고리가 있는 경우, 해당 카테고리만 필터링
# 검색 기능 추가: search_type과 search_query 파라미터 지원
@api_view(['GET'])
def book_list(request):
    category_id = request.GET.get('category')
    search_type = request.GET.get('search_type', 'all')  # all, title, author, description
    search_query = request.GET.get('search_query', '')
    
    books = Book.objects.select_related('author')
    
    # 카테고리 필터링
    if category_id:
        books = books.filter(category__id=category_id)
    
    # 검색 기능
    if search_query:
        if search_type == 'title':
            books = books.filter(title__icontains=search_query)
        elif search_type == 'author':
            books = books.filter(author__name__icontains=search_query)
        elif search_type == 'description':
            books = books.filter(description__icontains=search_query)
        elif search_type == 'all':
            books = books.filter(
                Q(title__icontains=search_query) |
                Q(author__name__icontains=search_query) |
                Q(description__icontains=search_query)
            )
    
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