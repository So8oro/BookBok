from django.db import models
from django.conf import settings

# Create your models here.

class TagCategory(models.Model):
    """태그 카테고리 (분위기/감성, 전개/구성 등)"""
    name = models.CharField(max_length=50)
    emoji = models.CharField(max_length=10, blank=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order', 'name']
        verbose_name = '태그 카테고리'
        verbose_name_plural = '태그 카테고리들'
    
    def __str__(self):
        return f"{self.emoji} {self.name}" if self.emoji else self.name
