# threads/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.thread_list),
    path('create/', views.create_thread),
    path('<int:thread_id>/', views.thread_detail),
    path('<int:thread_id>/update/', views.update_thread),
    path('<int:thread_id>/delete/', views.delete_thread),
    path('<int:thread_id>/comments/', views.create_comment),
    path('comments/<int:comment_id>/update/', views.update_comment),
    path('comments/<int:comment_id>/delete/', views.delete_comment),
    path('book/<int:book_id>/', views.book_threads),
]
