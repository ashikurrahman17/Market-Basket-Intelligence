from django.urls import path
from . import views

urlpatterns = [
    path('', views.upload_view, name='upload'),
    path('dashboard/<int:pk>/', views.dashboard_view, name='dashboard'),
]