from django.urls import path
from . import views

urlpatterns = [
    # FIX 1: Changed 'views.dashboard name' to 'views.dashboard, name='
    # FIX 2: Added a closing parenthesis for the path function call
    path('', views.dashboard, name='dashboard'),
    path('', views.login, name='login'),
]