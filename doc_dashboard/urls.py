from django.urls import path
from doc_dashboard.views import *

app_name = "doc_dashboard"
urlpatterns = [
    path('', doc_dashboard, name='doc_dashboard'),
    path('logout/', logout_view, name='logout'),
]