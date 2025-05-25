from rest_framework import serializers
from .models import User
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)
    password2 = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ('email', 'nickname', 'password', 'password2')

    def validate(self, data):
        if data['password'] != data['password2']:
            raise serializers.ValidationError("비밀번호가 서로 일치하지 않습니다.")
        return data

    def create(self, validated_data):
        validated_data.pop('password2')  # DB에 저장할 필요 없음
        return User.objects.create_user(**validated_data)


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token['nickname'] = user.nickname  # 커스텀 클레임 추가 가능
        return token

    def validate(self, attrs):
        # email로 로그인 처리
        attrs['username'] = attrs.get('email')
        data = super().validate(attrs)

        # 사용자 정보도 함께 응답
        data['user'] = {
            'id': self.user.id,
            'email': self.user.email,
            'nickname': self.user.nickname,
        }

        return data


