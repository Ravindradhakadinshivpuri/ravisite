from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login, name='login'),
    path('company/', views.company, name='company'),
    path('team/', views.team, name='team'),
    path('about/', views.about, name='about'),
    path('info/', views.info, name='info'),
    path('python/', views.python, name='python'),
    path('learn/', views.learn, name='learn'),
    path('java/', views.java, name='java'),
    path('css/', views.css, name='css'),
    path('co/', views.co, name='co'),
    path('html/', views.html, name='html'),
]
