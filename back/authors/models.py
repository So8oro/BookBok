from django.db import models
from django.conf import settings

# Create your models here.
class Author(models.Model):
    name = models.CharField(max_length=100)
    photo = models.TextField()
    info = models.TextField()

    def __str__(self):
        return self.name

    @property
    def book_count(self):
        """작가가 쓴 책의 수"""
        return self.book_set.count()

    @property
    def avg_rating(self):
        """작가 책들의 평균 평점"""
        books = self.book_set.all()
        if not books:
            return None
        
        total_rating = sum(book.customer_review_rank for book in books if book.customer_review_rank)
        book_count = len([book for book in books if book.customer_review_rank])
        
        return total_rating / book_count if book_count > 0 else None

    class Meta:
        ordering = ['name']


class AuthorLike(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'author')