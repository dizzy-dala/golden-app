from django.urls import path
from academy import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('programs/', views.programs, name='programs'),
    path('coaches/', views.coaches, name='coaches'),
    path('contact/', views.contact, name='contact'),
    path('register/', views.register, name='register'),
]