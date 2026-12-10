from rest_framework import serializers
from .models import User, Post, Admin


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'name', 'email', 'username', 'headline', 'description', 'role', 'created_at']


class PostSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)

    class Meta:
        model = Post
        fields = ['id', 'title', 'content', 'excerpt', 'tags', 'author', 'created_at', 'updated_at']


class AdminSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Admin
        fields = ['id', 'user', 'auth_token', 'email', 'login_expiry', 'created_at', 'updated_at']
