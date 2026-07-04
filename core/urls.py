from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('mahsulot_qoshish/', views.mahsulot_qoshish, name='mahsulot_qoshish'),
    
]

