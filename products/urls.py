from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home'),
    path('create/', views.create_product, name='create_product'),
    path('get_product/', views.get_product, name='get_product'),
    path('getProductById/<int:id>/', views.getProductById, name='getProductById'),
    path('update/<int:id>/', views.update_product, name='update_product'),
    path('delete/<int:id>/', views.delete_product, name='delete_product'),
    ]