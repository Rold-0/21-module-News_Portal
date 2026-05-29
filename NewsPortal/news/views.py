from django.views.generic import ListView, DetailView
from .models import Category, Post, CategorySubscription
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.urls import reverse

class CategoryListView(ListView):
    model = Category
    template_name = 'news/category_list.html'
    context_object_name = 'categories'

class CategoryDetailView(DetailView):
    model = Category
    template_name = 'news/category_detail.html'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['posts'] = self.object.posts.filter(published=True).order_by('-created_at')
        return ctx

class PostDetailView(DetailView):
    model = Post
    template_name = 'news/post_detail.html'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'

@login_required
def subscribe_to_category(request, category_id):
    cat = get_object_or_404(Category, id=category_id)
    CategorySubscription.objects.get_or_create(user=request.user, category=cat)
    return redirect(request.META.get('HTTP_REFERER', reverse('news:category_detail', args=[cat.slug])))

@login_required
def unsubscribe_from_category(request, category_id):
    cat = get_object_or_404(Category, id=category_id)
    CategorySubscription.objects.filter(user=request.user, category=cat).delete()
    return redirect(request.META.get('HTTP_REFERER', reverse('news:category_detail', args=[cat.slug])))
