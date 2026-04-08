import csv 
from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import FlightResult
from .scraper import TicketScraper

def ticket_list(request):
    # Qiymətə görə sıralayırıq
    tickets = FlightResult.objects.all().order_by('price')
    return render(request, 'tickets/index.html', {'tickets': tickets})

def run_scraper(request):
    # Formadan gələn məlumatları götürürük
    from_city = request.GET.get('from', 'Baku')
    to_city = request.GET.get('to', 'Istanbul')
    target = request.GET.get('target_price')

    # Köhnə axtarışları təmizləyirik
    FlightResult.objects.all().delete()

    # Skraperi işə salırıq
    scraped_data = TicketScraper.get_data(from_city, to_city)

    for item in scraped_data:
        # BURADA DÜZƏLİŞ EDİLDİ: cretae -> create
        FlightResult.objects.create(
            airline=item['airline'],
            price=item['price'],
            departure_time=item['time'],
            link=item['link'],
            from_city=from_city,
            to_city=to_city,
            target_price=target if target else None 
        )
    return redirect('home')

def export_csv(request):
    response = HttpResponse(content_type='text/csv; charset=utf-16')
    response['Content-Disposition'] = 'attachment; filename="ucuz_biletler.csv"'

    writer = csv.writer(response, delimiter='\t')
    writer.writerow(['Marşrut', 'Aviaşirkət', 'Qiymət', 'Uçuş Vaxtı', 'Link'])

    tickets = FlightResult.objects.all()
    for t in tickets:
        route = f"{t.from_city} -> {t.to_city}"
        writer.writerow([route, t.airline, t.price, t.departure_time, t.link])

    return response