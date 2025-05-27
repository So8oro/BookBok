from rest_framework import serializers
from .models import TagCategory
from books.models import Tag, TagRating

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ['id', 'name', 'description']

class TagCategorySerializer(serializers.ModelSerializer):
    tags = TagSerializer(many=True, read_only=True)
    
    class Meta:
        model = TagCategory
        fields = ['id', 'name', 'emoji', 'order', 'tags']

class TagRatingSerializer(serializers.ModelSerializer):
    tag_name = serializers.CharField(source='tag.name', read_only=True)
    
    class Meta:
        model = TagRating
        fields = ['id', 'tag', 'tag_name', 'created_at']
        read_only_fields = ['user', 'book']

class BookTagStatsSerializer(serializers.Serializer):
    """도서의 태그 통계"""
    tag_id = serializers.IntegerField()
    tag_name = serializers.CharField()
    category_name = serializers.CharField()
    category_emoji = serializers.CharField()
    count = serializers.IntegerField()
    percentage = serializers.FloatField()

class TagRatingCreateSerializer(serializers.Serializer):
    """태그 평가 생성용 시리얼라이저"""
    tag_ids = serializers.ListField(
        child=serializers.IntegerField(),
        min_length=1,
        max_length=5,
        help_text="선택할 태그 ID 목록 (1-5개)"
    ) 