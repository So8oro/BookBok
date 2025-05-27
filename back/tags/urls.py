from django.urls import path
from . import views

app_name = 'tags'

urlpatterns = [
    # 태그 카테고리 목록
    path('categories/', views.TagCategoryListView.as_view(), name='tag-categories'),
    
    # 도서별 태그 통계
    path('books/<int:book_id>/stats/', views.book_tag_stats, name='book-tag-stats'),
    
    # 사용자의 도서 태그 평가
    path('books/<int:book_id>/user-tags/', views.user_book_tags, name='user-book-tags'),
    
    # 도서 태그 평가하기
    path('books/<int:book_id>/rate/', views.rate_book_tags, name='rate-book-tags'),
    
    # 특정 태그 평가 삭제
    path('books/<int:book_id>/tags/<int:tag_id>/', views.delete_book_tag_rating, name='delete-book-tag-rating'),
] 