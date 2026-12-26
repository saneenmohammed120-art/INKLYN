from django.contrib import admin
from .models import Blog, Category, BlogLike, Comment

admin.site.register(Category)
admin.site.register(Blog)
admin.site.register(BlogLike)
admin.site.register(Comment)
