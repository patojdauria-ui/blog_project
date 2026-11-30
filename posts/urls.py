
from django.urls import path
from . import views

urlpatterns = [
    path('', views.acerca, name='inicio'),
    path('acerca/', views.acerca, name='acerca'),
]