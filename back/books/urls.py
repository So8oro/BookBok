from django.urls import path
from books import views

urlpatterns = [
    path('', views.book_list),
    path('categories/',views.category_list),
    path('<int:pk>/', views.book_detail),
]
