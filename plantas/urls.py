from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('planta/<int:planta_id>/', views.detalhe, name='detalhe'),
    path('planta/<int:planta_id>/regar/', views.regar, name='regar'),
    path('nova/', views.cadastrar, name='cadastrar'),
]
