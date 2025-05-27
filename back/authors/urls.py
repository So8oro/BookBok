from django.urls import path
from . import views

urlpatterns = [
    # 작가 목록 (검색 기능 포함)
    path('', views.AuthorListView.as_view(), name='author-list'),
    
    # 작가 상세 정보
    path('<int:pk>/', views.AuthorDetailView.as_view(), name='author-detail'),
    
    # 작가 좋아요/좋아요 취소
    path('<int:author_id>/like/', views.author_like, name='author-like'),
    
    # 작가 좋아요 상태 확인
    path('<int:author_id>/like-status/', views.author_like_status, name='author-like-status'),
    
    # 사용자가 좋아요한 작가 목록
    path('liked/', views.user_liked_authors, name='user-liked-authors'),
] 