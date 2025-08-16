from django.http import HttpResponse
import requests

def consume_message(request):
    url = 'http://127.0.0.1:8000/api/test/message/'  # ده endpoint بتاع MS1
    response = requests.get(url)  # بنعمل GET request
    return HttpResponse(f"Message from MS1 -> {response.text}")
