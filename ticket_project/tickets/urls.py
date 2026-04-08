from django.urls import path
from .views import ticket_list, run_scraper, export_csv

urlpatterns = [
    path('', ticket_list, name='home'),
    path('run/', run_scraper, name='run_scraper'),
    path('export/', export_csv, name='export_csv'),
]