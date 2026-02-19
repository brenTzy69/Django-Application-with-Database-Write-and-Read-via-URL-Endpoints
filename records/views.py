from django.http import HttpResponse
from .models import TextRecord

def add_record(request):
    TextRecord.objects.create(content="Sample text inserted!")
    return HttpResponse("Record added successfully!")

def show_records(request):
    records = TextRecord.objects.all()
    output = ""
    for record in records:
        output += record.content + "<br>"
    return HttpResponse(output)
