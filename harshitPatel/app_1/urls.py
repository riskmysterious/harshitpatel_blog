from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("about/", views.about, name="about"),
    path("blog/", views.blog, name="blog"),
    path("community/", views.community, name="community"),
    path("tool/", views.tool, name="tool"),
    path("signup/", views.signup, name="signup"),
    path("login/", views.login, name="login"),

]