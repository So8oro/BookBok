from django.conf import settings
from django.db import models
from authors.models import Author

class Category(models.Model):
    name = models.CharField(max_length=100)


class Book(models.Model):
    title = models.CharField(max_length=255)
    # Author을 참조할 때 import 해주는 방법/'authors.Author' 처럼 문자열로 참조하는 방법 있음...
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    publisher = models.CharField(max_length=100)
    # 이름을 thumbnail_url에서 cover로 바꿈  
    cover = models.TextField()
    description = models.TextField()
    isbn = models.CharField(max_length=13)
    pub_date = models.DateField()
    customer_review_rank = models.IntegerField()
    subTitle = models.CharField(max_length=100, blank=True)


class Tag(models.Model):
    name = models.CharField(max_length=100)
    category = models.ForeignKey('tags.TagCategory', on_delete=models.CASCADE, related_name='tags', null=True, blank=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['category__order', 'name']
    
    def __str__(self):
        return f"#{self.name}"


class TagRating(models.Model):
    # settings.py의 기본 USER MODEL 사용하는거 맞겠지?
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    tag = models.ForeignKey(Tag, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)


class BookLike(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
