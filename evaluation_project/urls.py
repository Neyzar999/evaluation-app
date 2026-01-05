from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.evaluation_view, name='evaluation_form'),
    path('summary/<int:pk>/', views.summary_view, name='evaluation_summary'),
]