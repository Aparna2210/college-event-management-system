from django.urls import path
from . import views

urlpatterns = [
    path('', views.event_list, name='events'),
    path('register/<int:event_id>/', views.register, name='register'),
    path('registrations/', views.registrations_list, name='registrations'),
    path('winners/', views.winners_list, name='winners'),
    path('certificate/<int:registration_id>/', views.generate_certificate, name='certificate'),
    path('event/<int:event_id>/', views.event_detail, name='event_detail'),
]