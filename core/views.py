from django.shortcuts import render
from articles.models import Blog

def home(request):
    blogs = Blog.objects.filter(status="approved").select_related("author", "category").order_by("-created_at")[:6]
    popular_blogs = Blog.objects.filter(status="approved").order_by("-views")[:5]
    return render(request, "home.html", {"blogs": blogs, "popular_blogs": popular_blogs})
