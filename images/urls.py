from django.urls import path
from . import views

app_name = 'images'

urlpatterns = [
    path('create/', views.image_create, name='create'),
    path('detail/<int:id>/<slug:slug>/', views.image_detail, name='detail'),
    path('like/', views.image_like, name='like'),
    path('', views.image_list, name='list'),
]

# RESPONSÁVEL POR: mapear as URLs do app images para suas respectivas views,
# definindo o namespace 'images' usado em {% url 'images:...' %}.