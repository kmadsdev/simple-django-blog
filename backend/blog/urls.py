from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    # Health
    path('health', views.health_check_view, name='health'),

    # Auth
    path('auth/login', views.login_view, name='login'),

    # User
    path('user/profile', views.profile_view, name='profile'),

    # Posts
    path('posts/all', views.all_posts_view, name='all_posts'),
    path('posts/by-me', views.my_posts_view, name='my_posts'),
    path('posts/by-user', views.user_posts_view, name='user_posts'),
    path('posts/publish', views.publish_post_view, name='publish'),
    path('posts/edit', views.edit_post_view, name='edit'),
    path('posts/by-id', views.delete_post_view, name='delete_post'),

    # Admin
    path('admin/dashboard', views.admin_dashboard_view, name='admin_dashboard'),
    path('admin/auth/login', views.admin_login_view, name='admin_login'),
]
