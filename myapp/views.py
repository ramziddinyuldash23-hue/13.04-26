
from django.http import HttpResponse
from .tasks import my_task
# Create your views here.

def test_view(request):
    my_task.delay("RAMA")
    return HttpResponse("<h1>Hello, World!</h1>")
