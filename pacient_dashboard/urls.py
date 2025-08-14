from django.urls import path
from pacient_dashboard.views import *

app_name = "pacient_dashboard" 
urlpatterns = [
    path('', pac_dashboard, name='pacient_dashboard'),
    path('logout/', logout_view, name='logout'),
]