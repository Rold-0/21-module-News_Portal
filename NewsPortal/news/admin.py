from django.contrib import admin
from .models import Category, Post, CategorySubscription

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("name",)}

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "author", "created_at", "published")
    prepopulated_fields = {"slug": ("title",)}

@admin.register(CategorySubscription)
class CategorySubscriptionAdmin(admin.ModelAdmin):
    list_display = ("user", "category", "subscribed_at")
