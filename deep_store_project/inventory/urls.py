from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('add/', views.product_create, name='product_create'),
    path('edit/<int:pk>/', views.product_update, name='product_update'),
    path('delete/<int:pk>/', views.product_delete, name='product_delete'),
    path('upload/', views.upload_csv, name='upload_csv'),
    path('autocomplete/', views.autocomplete, name='autocomplete'),
    path('invoice/', views.invoice_view, name='invoice_view'),

]
