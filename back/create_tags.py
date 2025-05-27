import os
import django

# Django 설정
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bookbok.settings')
django.setup()

from tags.models import TagCategory
from books.models import Tag

# 태그 카테고리 생성
categories_data = [
    {'name': '분위기/감성', 'emoji': '📘', 'order': 1},
    {'name': '전개/구성', 'emoji': '📖', 'order': 2},
    {'name': '사유/주제', 'emoji': '🧠', 'order': 3},
    {'name': '캐릭터 중심', 'emoji': '🤹', 'order': 4},
    {'name': '문체/언어', 'emoji': '💬', 'order': 5},
    {'name': '독서 상황/추천 용도', 'emoji': '💡', 'order': 6},
    {'name': '장르 기반', 'emoji': '📚', 'order': 7},
]

# 태그 데이터
tags_data = {
    '분위기/감성': [
        '잔잔한', '감동적인', '우울한', '몽환적인', '차분한', 
        '따뜻한', '슬픈', '냉소적인', '유쾌한', '위트있는'
    ],
    '전개/구성': [
        '몰입감있는', '반전있는', '지루하지않은', '전개빠른', '서사중심',
        '설정집중형', '단편모음', '치밀한구성', '복선회수완벽', '여운이남는'
    ],
    '사유/주제': [
        '철학적인', '사회비판적인', '정치적인', '페미니즘적시각', '실존주의적',
        '환경의식있는', '역사반추', '심리묘사뛰어남', '자아성찰', '교육적'
    ],
    '캐릭터 중심': [
        '입체적인인물', '성장형주인공', '카리스마있는주인공', '빌런매력', 
        '연대하는인물들', '현실적인인간상', '개그캐릭터'
    ],
    '문체/언어': [
        '시적인문장', '간결한문체', '비유가풍부한', '현학적인', '대화중심서술',
        '문체가독특한', '가독성좋음', '감각적인표현'
    ],
    '독서 상황/추천 용도': [
        '휴가지에서읽기좋은', '잠들기전추천', '하루만에읽는', '생각할거리주는',
        '마음치유되는', '토론용좋은책', '문해력키우는책', '초보자추천', '읽고나서추천하고싶은'
    ],
    '장르 기반': [
        '추리', '로맨스', 'SF', '판타지', '역사', '자기계발', 
        '에세이', '논픽션', '청소년소설', '고전문학'
    ]
}

# 카테고리 생성
for cat_data in categories_data:
    category, created = TagCategory.objects.get_or_create(
        name=cat_data['name'],
        defaults={
            'emoji': cat_data['emoji'],
            'order': cat_data['order']
        }
    )
    if created:
        print(f"카테고리 생성: {category}")

# 태그 생성
for category_name, tag_names in tags_data.items():
    try:
        category = TagCategory.objects.get(name=category_name)
        for tag_name in tag_names:
            tag, created = Tag.objects.get_or_create(
                name=tag_name,
                defaults={
                    'category': category,
                    'is_active': True
                }
            )
            if created:
                print(f"태그 생성: {tag}")
    except TagCategory.DoesNotExist:
        print(f"카테고리를 찾을 수 없습니다: {category_name}")

print("태그 데이터 생성 완료!") 