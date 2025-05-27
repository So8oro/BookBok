from django.contrib import admin
from .models import Author, AuthorLike

# Register your models here.

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ['name', 'book_count']
    search_fields = ['name', 'info']

@admin.register(AuthorLike)
class AuthorLikeAdmin(admin.ModelAdmin):
    list_display = ['user', 'author', 'created_at']
    list_filter = ['created_at']
