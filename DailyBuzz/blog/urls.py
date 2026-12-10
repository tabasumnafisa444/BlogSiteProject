from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('posts/', views.post_list, name='post_list'),

    path('post/<int:id>/', views.post_detail, name='post_detail'),

    path('create/', views.create_post, name='create_post'),

    path('update/<int:id>/', views.update_post, name='update_post'),

    path('delete/<int:id>/', views.delete_post, name='delete_post'),

    path('category/<int:category_id>/', views.category_posts, name='category_posts'),
]