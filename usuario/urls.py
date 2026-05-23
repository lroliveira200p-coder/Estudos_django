from django.urls import path
from . import views
from django.contrib.auth import views as user_views

urlpatterns = [
    path('login', user_views.LoginView.as_view(template_name="usuario/login.html"), name='login'),
]
