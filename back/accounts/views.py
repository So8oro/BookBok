from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.views import TokenObtainPairView
from django.db.models import Count, Q
from .serializers import RegisterSerializer, CustomTokenObtainPairSerializer

class RegisterView(APIView):
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': '회원가입 성공'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_profile(request):
    """사용자 프로필 정보 조회"""
    user = request.user
    
    # 기본 프로필 정보
    profile_data = {
        'id': user.id,
        'email': user.email,
        'nickname': user.nickname,
        'date_joined': user.created_at,  # created_at 필드 사용
    }
    
    return Response(profile_data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_activity_stats(request):
    """사용자 활동 통계"""
    user = request.user
    
    # 태그 평가 통계
    from books.models import TagRating
    tag_ratings = TagRating.objects.filter(user=user)
    rated_books_count = tag_ratings.values('book').distinct().count()
    total_tag_ratings = tag_ratings.count()
    
    # 쓰레드 통계
    from threads.models import Thread, Comment
    threads_count = Thread.objects.filter(user=user).count()
    comments_count = Comment.objects.filter(user=user).count()
    
    stats = {
        'rated_books_count': rated_books_count,
        'total_tag_ratings': total_tag_ratings,
        'threads_count': threads_count,
        'comments_count': comments_count,
    }
    
    return Response(stats)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_rated_books(request):
    """사용자가 평가한 도서 목록"""
    user = request.user
    
    from books.models import TagRating, Book
    from books.serializers import BookSerializer
    
    # 사용자가 평가한 책들
    rated_book_ids = TagRating.objects.filter(user=user).values_list('book_id', flat=True).distinct()
    rated_books = Book.objects.filter(id__in=rated_book_ids).select_related('author')
    
    # 각 책에 대한 사용자의 태그 정보 추가
    books_data = []
    for book in rated_books:
        book_data = BookSerializer(book).data
        
        # 해당 책에 대한 사용자의 태그들
        user_tags = TagRating.objects.filter(user=user, book=book).select_related('tag', 'tag__category')
        tags_data = []
        for rating in user_tags:
            tags_data.append({
                'id': rating.tag.id,
                'name': rating.tag.name,
                'category_name': rating.tag.category.name if rating.tag.category else None,
                'category_emoji': rating.tag.category.emoji if rating.tag.category else None,
                'created_at': rating.created_at
            })
        
        book_data['user_tags'] = tags_data
        book_data['rating_date'] = user_tags.first().created_at if user_tags.exists() else None
        books_data.append(book_data)
    
    # 최근 평가 순으로 정렬
    books_data.sort(key=lambda x: x['rating_date'], reverse=True)
    
    return Response(books_data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_threads(request):
    """사용자가 작성한 쓰레드 목록"""
    user = request.user
    
    from threads.models import Thread
    from threads.serializers import ThreadSerializer
    
    threads = Thread.objects.filter(user=user).select_related('book', 'book__author').order_by('-created_at')
    serializer = ThreadSerializer(threads, many=True)
    
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_comments(request):
    """사용자가 작성한 댓글 목록"""
    user = request.user
    
    from threads.models import Comment
    from rest_framework import serializers
    
    # 마이페이지용 댓글 시리얼라이저
    class MyPageCommentSerializer(serializers.ModelSerializer):
        thread = serializers.SerializerMethodField()
        
        class Meta:
            model = Comment
            fields = ('id', 'content', 'created_at', 'updated_at', 'thread')
        
        def get_thread(self, obj):
            if obj.thread:
                thread_data = {
                    'id': obj.thread.id,
                    'title': obj.thread.title,
                    'book': None
                }
                if obj.thread.book:
                    thread_data['book'] = {
                        'id': obj.thread.book.id,
                        'title': obj.thread.book.title,
                        'image': obj.thread.book.cover,
                        'author': {
                            'name': obj.thread.book.author.name if obj.thread.book.author else None
                        }
                    }
                return thread_data
            return None
    
    comments = Comment.objects.filter(user=user).select_related('thread', 'thread__book', 'thread__book__author').order_by('-created_at')
    serializer = MyPageCommentSerializer(comments, many=True)
    
    return Response(serializer.data)