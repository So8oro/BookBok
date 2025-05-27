from django.urls import path
from books import views

urlpatterns = [
    path('', views.book_list),
    path('categories/',views.category_list),
    path('<int:pk>/', views.book_detail),
    path('recommendations/', views.get_recommendations),
    path('sync-books/', views.sync_books_to_recombee),
    path('sync-interactions/', views.sync_user_interactions),
]
