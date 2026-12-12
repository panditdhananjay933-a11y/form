from django.urls import path
from . import views

app_name = 'applications'

urlpatterns = [
    path('', views.job_application_form, name='job_application_form'),
    path('success/<int:application_id>/', views.application_success, name='application_success'),
    path('list/', views.application_list, name='application_list'),
]




