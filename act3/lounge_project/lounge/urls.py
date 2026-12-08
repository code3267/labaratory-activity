from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.member_login, name='member_login'),
    path('dashboard/', views.lounge_dashboard, name='lounge_dashboard'),
    path('logout/', views.member_logout, name='member_logout'),
]