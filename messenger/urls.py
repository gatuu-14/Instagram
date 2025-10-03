from django.contrib import admin
from django.urls import path
from messenger import views

urlpatterns = [
    path("",views.home, name = 'home'),
    path("post_detail", views.post_detail, name= "post_detail"),
    path("create_post", views.create_post, name="create_post"),
    path("like_post", views.like_post, name="like_post"),
    path("user_profile/<str:username>/",views.user_profile,name = "user_profile"),
    
    
]