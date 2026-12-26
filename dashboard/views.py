from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import get_user_model, authenticate, login
from django.contrib import messages
from articles.forms import BlogForm
from django.db.models import Q

from articles.models import Blog, BlogLike, Comment

User = get_user_model()


def admin_login(request):
    if request.user.is_authenticated and request.user.is_staff:
        return redirect('admin_dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None and user.is_staff:
            login(request, user)
            return redirect('admin_dashboard')

        messages.error(request, 'Invalid admin username or password.')

    return render(request, 'admin_panel/login.html')


@staff_member_required(login_url='/dashboard/login/')
def admin_dashboard(request):

    context = {
        'total_users': User.objects.count(),
        'total_blogs': Blog.objects.count(),
        'pending_blogs': Blog.objects.filter(status='pending').count(),
        'approved_blogs': Blog.objects.filter(status='approved').count(),
        'rejected_blogs': Blog.objects.filter(status='rejected').count(),
        'total_likes': BlogLike.objects.count(),
        'total_comments': Comment.objects.count(),
        'recent_blogs': Blog.objects.order_by('-created_at')[:5],
        'popular_blogs': Blog.objects.order_by('-views')[:5],
    }

    return render(request, 'admin_panel/dashboard.html', context)


@staff_member_required(login_url='/dashboard/login/')
def pending_blogs(request):

    blogs = Blog.objects.filter(status='pending').select_related(
        'author', 'category'
    )

    return render(request, 'admin_panel/pending_blogs.html', {
        'blogs': blogs
    })


@staff_member_required(login_url='/dashboard/login/')
def approve_blog(request, blog_id):

    blog = get_object_or_404(Blog, id=blog_id)
    blog.status = 'approved'
    blog.save()

    return redirect('pending_blogs')


@staff_member_required(login_url='/dashboard/login/')
def reject_blog(request, blog_id):

    blog = get_object_or_404(Blog, id=blog_id)
    blog.status = 'rejected'
    blog.save()

    return redirect('pending_blogs')
@staff_member_required(login_url='/dashboard/login/')
def admin_edit_blog(request, blog_id):
    blog = get_object_or_404(Blog, id=blog_id)

    if request.method == 'POST':
        form = BlogForm(request.POST, request.FILES, instance=blog)

        if form.is_valid():
            form.save()
            messages.success(request, 'Blog updated successfully.')
            return redirect('admin_dashboard')

    else:
        form = BlogForm(instance=blog)

    return render(request, 'admin_panel/edit_blog.html', {
        'form': form,
        'blog': blog
    })    
@staff_member_required(login_url='/dashboard/login/')
def all_blogs(request):
    blogs = Blog.objects.select_related(
        'author', 'category'
    ).order_by('-created_at')

    search_query = request.GET.get('q', '').strip()
    status_filter = request.GET.get('status', '').strip()

    if search_query:
        blogs = blogs.filter(
            Q(title__icontains=search_query) |
            Q(author__username__icontains=search_query)
        )

    if status_filter in ['pending', 'approved', 'rejected']:
        blogs = blogs.filter(status=status_filter)

    return render(request, 'admin_panel/all_blogs.html', {
        'blogs': blogs,
        'search_query': search_query,
        'status_filter': status_filter,
    })    
@staff_member_required(login_url='/dashboard/login/')
def manage_users(request):
    users = User.objects.all().order_by('-date_joined')

    search_query = request.GET.get('q', '').strip()

    if search_query:
        users = users.filter(
            Q(username__icontains=search_query) |
            Q(email__icontains=search_query)
        )

    return render(request, 'admin_panel/users.html', {
        'users': users,
        'search_query': search_query,
    })    
@staff_member_required(login_url='/dashboard/login/')
def toggle_user_status(request, user_id):
    if request.method == 'POST':
        user = get_object_or_404(User, id=user_id)

        if user.is_staff or user.is_superuser:
            messages.error(request, 'Admin accounts cannot be deactivated here.')
        else:
            user.is_active = not user.is_active
            user.save()

            if user.is_active:
                messages.success(request, 'User account activated.')
            else:
                messages.success(request, 'User account deactivated.')

    return redirect('manage_users')    
@staff_member_required(login_url='/dashboard/login/')
def delete_user(request, user_id):
    if request.method == 'POST':
        user = get_object_or_404(User, id=user_id)

        if user.is_staff or user.is_superuser:
            messages.error(request, 'Admin accounts cannot be deleted.')
        else:
            username = user.username
            user.delete()
            messages.success(request, f'User {username} deleted successfully.')

    return redirect('manage_users')    