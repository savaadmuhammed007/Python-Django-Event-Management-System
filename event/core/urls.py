from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_event, name='add_event'),
    path('', views.event_list, name='event_list'),
    path('view/<int:pk>/', views.event_detail, name='event_detail'),
    path('edit/<int:pk>/', views.event_update, name='event_update'),
    path('delete/<int:pk>/', views.event_delete, name='event_delete'),
]


