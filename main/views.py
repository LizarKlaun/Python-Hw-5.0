from django.http import HttpResponse
import datetime

def current_datetime(request):
    now = datetime.datetime.now()
    return HttpResponse(f"Поточна дата і час: {now}")

def multiplication_table(request):
    html = "<h1>Таблиця множення</h1><table border='1'>"

    for i in range(1, 11):
        html += "<tr>"
        for j in range(1, 11):
            html += f"<td>{i*j}</td>"
        html += "</tr>"

    html += "</table>"
    return HttpResponse(html)

def programmer_day(request):
    import datetime

    year = datetime.datetime.now().year
    day256 = datetime.datetime(year, 1, 1) + datetime.timedelta(days=255)

    return HttpResponse(f"День програміста у {year}: {day256.date()}")