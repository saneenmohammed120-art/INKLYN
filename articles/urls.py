from django.urls import path
from . import views

app_name = "articles"

urlpatterns = [
    path("", views.blog_list, name="list"),
    path("create/", views.create_blog, name="create"),
    path("my-blogs/", views.my_blogs, name="my_blogs"),
    path("<int:pk>/", views.blog_detail, name="detail"),
    path("<int:pk>/like/", views.toggle_like, name="like"),
    path("<int:pk>/comment/", views.add_comment, name="comment"),
    path("<int:pk>/edit/", views.edit_blog, name="edit"),
]
