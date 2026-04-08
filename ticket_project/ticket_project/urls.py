from django.contrib import admin
from django.urls import path, include
from tickets.views import ticket_list

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', ticket_list, name='home'), # Ana səhifə üçün
    path('tickets/', include('tickets.urls')), # Digər funksiyalar üçün (run, export)
]