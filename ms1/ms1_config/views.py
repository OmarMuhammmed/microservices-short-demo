from django.http import HttpResponse


def dispaly_message(request):
    return HttpResponse("This is Message FROM MS1")