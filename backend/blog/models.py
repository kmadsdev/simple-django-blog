from django.db import models
from django.core.validators import MinLengthValidator, MaxLengthValidator


class User(models.Model):
    name = models.CharField(max_length=12)
    email = models.EmailField(max_length=12)
    password = models.CharField(max_length=99)
    username = models.CharField(max_length=12)
    headline = models.TextField(blank=True)
    description = models.TextField(blank=True)
    role = models.TextField(default="member")
    created_at = models.DateField(auto_now_add=True)


class Post(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=55, validators=[MinLengthValidator(5)])
    content = models.TextField(validators=[MinLengthValidator(5), MaxLengthValidator(255)])
    excerpt = models.TextField(blank=True)
    tags = models.JSONField(default=list)
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)


class Admin(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    auth_token = models.CharField(max_length=125)
    email = models.EmailField()
    password = models.CharField(max_length=99)
    login_expiry = models.DateField(null=True)
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)


