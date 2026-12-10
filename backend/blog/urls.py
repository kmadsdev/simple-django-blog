from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    # Health
    path('health', views.health_check, name='health'),

    # Auth
    path('auth/login', views.login, name='login'),

    # User
    path('user/profile', views.profile, name='profile'),

    # Posts
    path('posts/all', views.all_posts, name='all_posts'),
    path('posts/by-me', views.my_posts, name='my_posts'),
    path('posts/by-user', views.user_posts, name='user_posts'),
    path('posts/publish', views.publish_post, name='publish'),
    path('posts/edit', views.edit_post, name='edit'),
    path('posts/by-id', views.delete_post, name='delete_post'),

    # Admin
    path('admin/auth/login', views.admin_login, name='admin_login'),
    path('admin/dashboard', views.admin_dashboard, name='admin_dashboard'),
]
