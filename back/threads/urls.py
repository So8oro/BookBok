# threads/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.thread_list),
    path('create/', views.create_thread),
    path('<int:thread_id>/', views.thread_detail),
    path('<int:thread_id>/delete/', views.delete_thread),
]
