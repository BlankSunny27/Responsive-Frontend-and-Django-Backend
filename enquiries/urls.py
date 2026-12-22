
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('api/enquiries/', views.enquiry_api, name='enquiry_api'),
]
