from django.urls import path
from .views import (
    RegisterView, user_profile, user_activity_stats, 
    user_rated_books, user_threads, user_comments
)

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('profile/', user_profile, name='user_profile'),
    path('stats/', user_activity_stats, name='user_activity_stats'),
    path('rated-books/', user_rated_books, name='user_rated_books'),
    path('threads/', user_threads, name='user_threads'),
    path('comments/', user_comments, name='user_comments'),
]