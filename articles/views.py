from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import BlogForm, CommentForm
from .models import Blog, BlogLike
from django.db.models import Q

def blog_list(request):
    blogs = Blog.objects.filter(
        status="approved"
    ).select_related("author", "category")

    search_query = request.GET.get("q", "").strip()

    if search_query:
        blogs = blogs.filter(
            Q(title__icontains=search_query) |
            Q(content__icontains=search_query)
        )

    return render(request, "articles/blog_list.html", {
        "blogs": blogs,
        "search_query": search_query,
    })

def blog_detail(request, pk):
    blog = get_object_or_404(Blog, pk=pk, status="approved")
    # Count at most one view per browser session for this blog.
    viewed_key = f"viewed_blog_{blog.pk}"
    if not request.session.get(viewed_key):
        Blog.objects.filter(pk=blog.pk).update(views=blog.views + 1)
        blog.refresh_from_db()
        request.session[viewed_key] = True
    liked = request.user.is_authenticated and blog.likes.filter(user=request.user).exists()
    return render(request, "articles/blog_detail.html", {
        "blog": blog, "liked": liked, "comment_form": CommentForm()
    })

@login_required
def create_blog(request):
    if request.method == "POST":
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
            blog = form.save(commit=False)
            blog.author = request.user
            blog.status = "pending"
            blog.save()
            return redirect("articles:my_blogs")
    else:
        form = BlogForm()
    return render(request, "articles/create_blog.html", {"form": form})

@login_required
def my_blogs(request):
    blogs = Blog.objects.filter(
        author=request.user
    ).order_by("-created_at")

    context = {
        "blogs": blogs,
        "approved_count": blogs.filter(status="approved").count(),
        "pending_count": blogs.filter(status="pending").count(),
    }

    return render(request, "articles/my_blogs.html", context)

@login_required
@require_POST
def toggle_like(request, pk):
    blog = get_object_or_404(Blog, pk=pk, status="approved")
    like, created = BlogLike.objects.get_or_create(user=request.user, blog=blog)
    if not created:
        like.delete()
    return redirect("articles:detail", pk=pk)

@login_required
@require_POST
def add_comment(request, pk):
    blog = get_object_or_404(Blog, pk=pk, status="approved")
    form = CommentForm(request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.user = request.user
        comment.blog = blog
        comment.save()
    return redirect("articles:detail", pk=pk)

@login_required
def edit_blog(request, pk):
    blog = get_object_or_404(
        Blog,
        pk=pk,
        author=request.user
    )

    if request.method == "POST":
        form = BlogForm(request.POST, request.FILES, instance=blog)

        if form.is_valid():
            updated_blog = form.save(commit=False)
            updated_blog.status = "pending"
            updated_blog.rejection_reason = ""
            updated_blog.save()

            return redirect("articles:my_blogs")

    else:
        form = BlogForm(instance=blog)

    return render(request, "articles/edit_blog.html", {
        "form": form,
        "blog": blog
    })