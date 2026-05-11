from django.urls import path
from . import views

urlpatterns = [
    # Головна та статичні сторінки
    path('', views.index, name='home'),
    path('about/', views.about, name='about'),
    path('contacts/', views.contacts, name='contacts'),
    path('calculate/<int:age>/', views.calculate, name='calculate'),

    # Клієнти (тільки адмін)
    path('clients/', views.client_list, name='client_list'),
    path('clients/create/', views.client_create, name='client_create'),
    path('clients/edit/<int:id>/', views.client_edit, name='client_edit'),
    path('clients/delete/<int:id>/', views.client_delete, name='client_delete'),

    # Договори (client_id обов'язковий)
    path('contracts/<int:client_id>/', views.contract_list, name='contract_list'),
    path('contracts/create/<int:client_id>/', views.contract_create, name='contract_create'),
    path('contracts/edit/<int:id>/<int:client_id>/', views.contract_edit, name='contract_edit'),
    path('contracts/delete/<int:id>/<int:client_id>/', views.contract_delete, name='contract_delete'),
]