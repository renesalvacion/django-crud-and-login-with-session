from django.urls import path, include
from . import views

urlpatterns = [
    path("", views.viewLogin, name="login"),
    path("register/", views.Register, name="login"),
    path("home/", views.Home, name="home"),
    path("edit/<int:id>", views.getEdit, name="edit"),
    path("delete/<int:id>", views.getDelete, name="delete"),
    path("getdata/", views.resGet, name="getdata"),
    path("logout/", views.viewLogout, name="logout")
]
