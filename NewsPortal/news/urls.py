from django.urls import path
from . import views

app_name = 'news'

urlpatterns = [
    path('', views.CategoryListView.as_view(), name='category_list'),
    path('category/<slug:slug>/', views.CategoryDetailView.as_view(), name='category_detail'),
    path('post/<slug:slug>/', views.PostDetailView.as_view(), name='post_detail'),
    path('subscribe/<int:category_id>/', views.subscribe_to_category, name='subscribe'),
    path('unsubscribe/<int:category_id>/', views.unsubscribe_from_category, name='unsubscribe'),
]
