from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from .views import logout_view

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    #path('logout/', views.logout, name='logout'),
    path("logout/", logout_view, name="logout"),
]