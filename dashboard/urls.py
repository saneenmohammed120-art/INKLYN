from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.admin_login, name='admin_login'),
    path('', views.admin_dashboard, name='admin_dashboard'),
    path('pending/', views.pending_blogs, name='pending_blogs'),
    path('approve/<int:blog_id>/', views.approve_blog, name='approve_blog'),
    path('reject/<int:blog_id>/', views.reject_blog, name='reject_blog'),
    path('edit/<int:blog_id>/', views.admin_edit_blog, name='admin_edit_blog'),
    path('all-blogs/', views.all_blogs, name='all_blogs'),
    path('users/', views.manage_users, name='manage_users'),
    path('users/toggle/<int:user_id>/', views.toggle_user_status, name='toggle_user_status'),
    path('users/delete/<int:user_id>/', views.delete_user, name='delete_user'),
]