from django.contrib import admin
from .models import TagCategory
from books.models import Tag, TagRating

@admin.register(TagCategory)
class TagCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'emoji', 'order', 'tag_count']
    list_editable = ['order']
    ordering = ['order', 'name']
    
    def tag_count(self, obj):
        return obj.tags.count()
    tag_count.short_description = '태그 수'

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'is_active', 'rating_count']
    list_filter = ['category', 'is_active']
    search_fields = ['name', 'description']
    list_editable = ['is_active']
    ordering = ['category__order', 'name']
    
    def rating_count(self, obj):
        return obj.tagrating_set.count()
    rating_count.short_description = '평가 수'

@admin.register(TagRating)
class TagRatingAdmin(admin.ModelAdmin):
    list_display = ['user', 'book', 'tag', 'created_at']
    list_filter = ['tag__category', 'created_at']
    search_fields = ['user__username', 'book__title', 'tag__name']
    readonly_fields = ['created_at']
    ordering = ['-created_at']
