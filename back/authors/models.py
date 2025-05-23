from django.db import models

# Create your models here.
class Author(models.Model):
    name = models.CharField(max_length=100)
    photo = models.TextField(blank=True)
    info = models.TextField()


class AuthorLike(models.Model):
    pass